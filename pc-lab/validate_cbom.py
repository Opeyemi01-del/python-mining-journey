from pathlib import Path

from cyclonedx.schema import SchemaVersion
from cyclonedx.validation.json import JsonStrictValidator

text = Path("pc-lab/cbom.json").read_text()
error = JsonStrictValidator(SchemaVersion.V1_6).validate_str(text)
print("Valid CycloneDX 1.6" if error is None else error)