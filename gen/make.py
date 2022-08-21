
from jinja2 import Environment, FileSystemLoader, select_autoescape, StrictUndefined
from fields import FIELDS


class Generator:
    """
    handles file generation with jinja2, sass, or just copying
    """

    def __init__(
        self, jinja_root_folder: str
    ):
        self.jinja_root_folder = jinja_root_folder
        self.env = Environment(
            loader=FileSystemLoader(jinja_root_folder),
            autoescape=select_autoescape(),
            undefined=StrictUndefined,
            # lstrip_blocks = True,
        )

    def get_render_data(self, config):
        """
        gets rendering variables from config
        """

        self.data = {
            "FIELDS": FIELDS,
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

