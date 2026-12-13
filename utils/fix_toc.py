import re
import sys

from content_snippet import get_file_description
from helper import is_file_modified, is_file_updated_more_than, read_json
from writer import process_file

start_tag = "<!--SCRIPTS_COUNT-->"
end_tag = "<!--SCRIPTS_COUNT-END-->"
readme_start_tag = "<!--README-TOC-->"
readme_end_tag = "<!--README-TOC-END-->"

reg_group_toc = r'href="(.*?)"'  # 脚本目录导航
reg_return = r'<div align="right"><a href="(.*?)">(.*?)</a></div>'  # 每个脚本组下的返回
reg_readme = r"\((#[^)]+)\)"  # readme导航
# 相对路径开头的 ./ 或 ../（HTML 属性和 Markdown 链接）
reg_relative = re.compile(r'((?:href|src|srcset)="|\]\()(\.\.?/)')


group_toc_template = 'href="{}"'
return_link_template = '<div align="right"><a href="{}">{}</a></div>'
readme_toc_template = "({})"

if is_file_updated_more_than("docs/README.md", 15):
    print("[SKIP] README.md 没有新提交，跳过处理TOC。")
    #sys.exit(0)

docs = read_json("utils/docs/translate_readme.json")


def replace_links(match, template):
    original_link = match.group(1)
    updated_link = original_link.replace(" ", "-")
    return template.format(updated_link, *match.groups()[1:])


def add_parent_level(match):
    # ./ -> ../    ../ -> ../../
    new_prefix = '../' if match.group(2) == './' else '../../'
    return match.group(1) + new_prefix


for item in docs['files']:
    source = item['source']
    if source == "docs/README.md":
        target = item['target']
        target.append('')  # 修复 docs/README.md
        for lang in target:
            readme = f"docs/{lang}/README.md"
            if not is_file_modified(readme):
                continue
            # 脚本toc
            old = get_file_description(readme, start_tag, end_tag)
            new = re.sub(reg_group_toc, lambda match: replace_links(match, group_toc_template), old)
            process_file(readme, new, start_tag, end_tag, "head")

            # readme toc
            old = get_file_description(readme, readme_start_tag, readme_end_tag)
            new = re.sub(reg_readme, lambda match: replace_links(match, readme_toc_template), old)
            process_file(readme, new, readme_start_tag, readme_end_tag, "head")

            # 每个脚本组返回到脚本toc的链接
            with open(readme, 'r', encoding='utf-8', newline='\n') as file:
                content = file.read()
            updated_content = re.sub(reg_return, lambda match: replace_links(match, return_link_template), content)

            if lang != '':  # 跳过 docs/README.md
                # 增加上级相对路径，每个链接只处理一次
                updated_content = reg_relative.sub(add_parent_level, updated_content)

            with open(readme, 'w', encoding='utf-8', newline='\n') as file:
                file.write(updated_content)
