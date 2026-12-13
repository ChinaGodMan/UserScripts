import os
import re

from content_snippet import get_file_description
from helper import get_md_files, get_repo_name, read_json, format_str
from writer import process_file

USE_FLAG = False
langmap = read_json('utils/docs/lang_map.json')
TIP_LOCALES = read_json('utils/docs/tip_locales.json')
national = []
for lang_dict in langmap["langs"]:
    for lang_code, lang_info in lang_dict.items():
        value = lang_info["flag"] + " " + lang_info["title"] if USE_FLAG else lang_info["title"]
        national.append({lang_code: value})

def apply_tip_locale(html: str, file: str = '') -> str:
    match = re.match(r'README_([a-zA-Z\-]+)\.md', file or '')
    lang_code = match.group(1) if match else "zh-CN"
    tip = TIP_LOCALES.get(lang_code) or TIP_LOCALES.get("zh-CN", "")
    return html.replace('{{tip_locale}}', tip)


def find_locale(key_to_find):
    for item in national:
        if key_to_find in item:
            return item[key_to_find]
    return None


def build_html(md_files, path, lang='zh-CN'):
    template_path = "utils/templates/SELECTOR.html"
    with open(template_path, 'r', encoding='utf-8') as file:
        html_template = file.read()
        html_template = format_str(html_template)
    base_url = f"https://github.com/{get_repo_name()}/blob/main/"
    links = []
    for file in md_files:
        match = re.match(r'README_([a-zA-Z\-]+)\.md', file)
        lang_code = match.group(1) if match else lang
        title = find_locale(lang_code)
        links.append(f'<a href="{base_url}{path}/{file}">{title}</a>')
    # 格式化的换行符
    links_html = " |\n        ".join(links)
    html = html_template.replace('{{links}}', links_html)
    return html


def main():
    json_path = 'docs/ScriptsPath.json'
    data = read_json(json_path)
    scripts = data.get('scripts', [])
    # 定义开始和结束标签
    start_tag = "<!--NAVIGATION-->"
    end_tag = "<!--NAVIGATION-END-->"
    for script in scripts:
        script_directory = script.get('directory', '')
        md_files = sorted(get_md_files(script_directory))

        # 生产占位 html
        descriptions = build_html(md_files, script_directory)
        p = False
        for md_file in md_files:
            file_path = os.path.join(script_directory, md_file)
            new_desc = apply_tip_locale(descriptions, md_file)
            old_desc = get_file_description(file_path, start_tag, end_tag) or "1"
            if old_desc + "\n" == new_desc:
              continue
            if not p :
              p = True
              print(f"----\033[94m[{script.get('name', '')}]\033[0m\033[92m 内容变化,执行替换:\033[0m")
            process_file(file_path, new_desc, start_tag, end_tag, "head")


if __name__ == "__main__":
    main()
