import requests
import click
import humanize

from jinja2 import Template
from colorama import Fore, Style, init


init(autoreset=True)


@click.command()
@click.option("--url", default="https://example.com")
def main(url):
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as error:
        raise click.ClickException(str(error))

    template = Template("""
HTTP REPORT
-----------
URL: {{ url }}
Status: {{ status }}
Size: {{ size }}
""")

    report = template.render(
        url=response.url,
        status=response.status_code,
        size=humanize.naturalsize(len(response.content))
    )

    print(Fore.GREEN + report + Style.RESET_ALL)


if __name__ == "__main__":
    main()
