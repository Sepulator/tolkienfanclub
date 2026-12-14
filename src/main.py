import os
import shutil
import sys

from extract_utils import extract_title
from markdown_to_html_node import markdown_to_html_node


def main():
    basepath = "/"
    if len(sys.argv) == 2:
        basepath = sys.argv[1]
    print(basepath)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    public_dir = os.path.join(base_dir, "docs")
    static_dir = os.path.join(base_dir, "static")
    copy_all_contents(static_dir, public_dir)

    content_path = os.path.join(base_dir, "content")
    template_path = os.path.join(base_dir, "template.html")
    generate_pages_recursive(content_path, template_path, public_dir, basepath)


def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str
) -> None:
    paths = os.listdir(dir_path_content)
    print(paths)

    for item in paths:
        item_path = os.path.join(dir_path_content, item)
        if os.path.isdir(item_path):
            dest_item_path = os.path.join(dest_dir_path, item)
            print(f"dir path to create {item_path} in {dest_item_path}")
            os.mkdir(dest_item_path)
            generate_pages_recursive(item_path, template_path, dest_item_path, basepath)
        else:
            dest_item_path = os.path.join(dest_dir_path, "index.html")
            print(f"file to generate from {item_path} to {dest_item_path}")
            generate_page(item_path, template_path, dest_item_path, basepath)


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        content = f.read()
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    html_content = markdown_to_html_node(content).to_html()
    title = extract_title(content)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html_content)
    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'src="{basepath}')
    with open(dest_path, "w", encoding="utf-8") as f:
        _ = f.write(template)


def copy_all_contents(src: str, dest: str) -> None:

    if not os.path.isdir(dest):
        os.mkdir(dest)
    else:
        shutil.rmtree(dest)
        os.mkdir(dest)

    if not os.path.isdir(src):
        raise FileNotFoundError(f"Directory to copy not found: {src}")

    print(src)
    print(dest)

    copy_files(src, dest)


def copy_files(src: str, dest: str) -> None:
    paths = os.listdir(src)
    print(paths)
    for item in paths:
        print(f"item to proceed: {item}")
        if os.path.isfile(os.path.join(src, item)):
            file_from = os.path.join(src, item)
            file_to = os.path.join(dest, item)
            print(f"copy file from {file_from} to {file_to}")
            _ = shutil.copy(file_from, file_to)
        else:
            dir_from = os.path.join(src, item)
            dir_to = os.path.join(dest, item)
            print(f"directoy to create {dir_from} in dest {dir_to}")
            os.mkdir(dir_to)
            copy_files(dir_from, dir_to)


main()
