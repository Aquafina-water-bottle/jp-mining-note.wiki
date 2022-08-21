
import os

from jinja2 import Environment, FileSystemLoader, select_autoescape, StrictUndefined

from fields import FIELDS


class Generator:
    """
    handles file generation with jinja2, sass, or just copying
    """

    def __init__(
        self, jinja_root_folder: str = ""
    ):
        self.jinja_root_folder = jinja_root_folder
        self.env = Environment(
            loader=FileSystemLoader(jinja_root_folder),
            autoescape=select_autoescape(),
            undefined=StrictUndefined,
            # lstrip_blocks = True,
        )

        with open(os.path.join("..", "..", "jp-mining-note", "yomichan_templates", "top.txt")) as f:
            top = f.read()

        with open(os.path.join("..", "..", "jp-mining-note", "yomichan_templates", "bottom.txt")) as f:
            bottom = f.read()

        self.data = {
            "FIELDS": FIELDS,
            "TOP_YOMICHAN": top,
            "BOTTOM_YOMICHAN": bottom,
        }

    def generate(
        self,
        input_file: str,
        output_file: str,
    ):
        """
        input and output is rooted at (repo root)/gen by default (ran under (root)/gen)
        """

        template = self.env.get_template(input_file)
        result = template.render(self.data)
        # output_file_path = os.path.join(self.root_folder, output_file)

        with open(output_file, "w") as file:
            file.write(result)



def main():
    generator = Generator()

    # TODO change to automated with _
    files = ["_Importing.md", "_Setup.md", "_PersonalSetup.md"]

    for file in files:
        input_file = file
        output_file = os.path.join("..", file[1:])

        generator.generate(input_file, output_file)



if __name__ == "__main__":
    main()

