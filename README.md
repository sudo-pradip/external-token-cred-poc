# external-token-cred-poc

Proof that a CLI tool (e.g. dbt) can resolve a user-supplied
`TokenCredential` class purely from a dotted-path string in config —
no static import, no entry-points registry — as long as the class is
pip-installed into the active venv.

## Layout

```
external-token-cred-poc/
├── consumer.py              # the "dbt" — only knows the dotted path
└── custom_creds/            # the user's company's credential package
    ├── pyproject.toml
    └── custom_creds/
        ├── __init__.py
        └── auth.py          # defines ExternalTokenCredential
```

`consumer.py` does **not** import `custom_creds` anywhere. It receives
`"custom_creds.auth.ExternalTokenCredential"` as a string (as it would
from `profiles.yml`) and loads it via `importlib`.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install ./custom_creds
python consumer.py
```

Expected output:

```
token=fake-token-for-alice-scope-h... expires_on=<unix-ts>
```

## Swap in a real credential

`consumer.py` only requires `get_token(*scopes) -> AccessToken`, which
is the `azure.core.credentials.TokenCredential` contract. Anything
shaped like that drops in unchanged — `DefaultAzureCredential`,
`ClientSecretCredential`, your own Vault/STS wrapper — by changing the
two strings in `profile`.
