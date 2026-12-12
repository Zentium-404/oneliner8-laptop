import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    text = "Screen's going dark. Don't save the work, save the memes. Tell my fan it screamed for nothing.\n"
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(text)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
