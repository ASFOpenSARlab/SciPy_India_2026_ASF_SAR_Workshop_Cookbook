import netrc
from getpass import getpass
from pathlib import Path


def ensure_earthdata_netrc(netrc_path=Path.home() / ".netrc",
                           host="urs.earthdata.nasa.gov"):
    """Make sure ~/.netrc has Earthdata Login credentials, prompting only if needed."""
    netrc_path = Path(netrc_path)

    if netrc_path.exists():
        try:
            if netrc.netrc(netrc_path).authenticators(host):
                return netrc_path          # already set up, nothing to do
        except netrc.NetrcParseError as e:
            raise ValueError(f"Can't read {netrc_path}; fix or remove it first: {e}") from None

    username = input("Earthdata Login username: ").strip()
    password = getpass("Earthdata Login password: ")
    if not username or not password:
        raise ValueError("Username and password are both required.")

    # create the file readable only by you, before the password goes in
    netrc_path.touch(mode=0o600, exist_ok=True)
    netrc_path.chmod(0o600)

    # quote values with spaces or special characters so .netrc parsers read them whole
    def quote(value):
        if value and not any(c.isspace() or c in '"\\#' for c in value):
            return value
        return '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'

    existing = netrc_path.read_text()
    separator = "\n" if existing and not existing.endswith("\n") else ""
    with netrc_path.open("a") as f:
        f.write(f"{separator}machine {host}\n"
                f"    login {quote(username)}\n"
                f"    password {quote(password)}\n")

    print(f"Wrote Earthdata Login credentials to {netrc_path}")
    return netrc_path