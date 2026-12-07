import argparse
import re
import subprocess
import tomllib
from typing import TypedDict


class Args(TypedDict):
    tag: str | None


def main():
    args = get_args()

    validate_changelog_format()

    changelog_version = get_latest_changelog_version()

    if args["tag"] is not None:
        version = args["tag"].lstrip("v")

        if version != changelog_version:
            raise Exception(
                "Tag version {} does not match the latest version {} in CHANGELOG.md".format(
                    version, changelog_version
                )
            )
    else:
        version = changelog_version

    validate_lip_toml(version)

    print("Release metadata is consistent for version {}".format(version))


def get_args() -> Args:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--tag",
        help="Release tag to validate. If omitted, the latest released version in CHANGELOG.md is used.",
    )

    args = parser.parse_args()

    return {
        "tag": args.tag,
    }


def validate_changelog_format():
    try:
        subprocess.run(
            f"npx changelog --format markdownlint",
            shell=True,
            check=True,
        )
    except subprocess.CalledProcessError as e:
        print("Have you installed it by `npm i -g keep-a-changelog`?")
        raise e


def get_latest_changelog_version() -> str:
    with open("CHANGELOG.md", "r", encoding="utf-8") as f:
        content = f.read()

    match = re.search(r"^## \[(\d+\.\d+\.\d+[^\]]*)\]", content, re.MULTILINE)

    if match is None:
        raise Exception("CHANGELOG.md has no released version")

    return match.group(1)


def validate_lip_toml(version: str):
    with open("lip.toml", "rb") as f:
        content = tomllib.load(f)

    if content.get("version") != version:
        raise Exception(
            "lip.toml has wrong version: expected {}, got {}".format(
                version, content.get("version")
            )
        )


if __name__ == "__main__":
    main()
