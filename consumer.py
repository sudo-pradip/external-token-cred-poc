"""
Stands in for dbt: a CLI-style script that has NO static import of
custom_creds.auth.ExternalTokenCredential. It only knows the dotted
path string (as it would from profiles.yml) and resolves the class
reflectively at runtime.
"""
import importlib


def load_credential(dotted_path: str, kwargs: dict):
    module_path, _, class_name = dotted_path.rpartition(".")
    cls = getattr(importlib.import_module(module_path), class_name)
    instance = cls(**kwargs)
    if not hasattr(instance, "get_token"):
        raise TypeError(
            f"{dotted_path} does not implement TokenCredential (missing get_token)"
        )
    return instance


# Simulating what would come from profiles.yml
profile = {
    "credential_class": "custom_creds.auth.ExternalTokenCredential",
    "credential_kwargs": {
        "token_url": "https://broker.internal/token",
        "user_id": "alice",
    },
}


if __name__ == "__main__":
    cred = load_credential(profile["credential_class"], profile["credential_kwargs"])
    token = cred.get_token("https://api.fabric.microsoft.com/.default")
    print(f"token={token.token[:30]}... expires_on={token.expires_on}")
