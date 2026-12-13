# UnlimitedBD Blackmagic Cloud Bridge

Created and owned by Shoukhin.

Inspect the currently connected Resolve project library and reconcile supplied local/proxy media manifests without exposing library names, addresses or credentials.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the example to compare externally obtained original/proxy hashes. Use --inspect with installed Resolve scripting access to report only redacted library types. Cloud library authentication and synchronization must be independently checked in Blackmagic Cloud.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Local, proxy and expected media ID/digest inventories; optional read-only Resolve project-library status.

Output: Missing and mismatched proxy evidence and redacted library-type counts.

Limitations: No Blackmagic Cloud login, credentials, undocumented cloud endpoints, uploads or sync actions. Resolve library discovery does not certify cloud authentication, replication or proxy delivery. Proxy digests refer to separately expected proxy encodes, not original media digests.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#BlackmagicCloud #DavinciResolve #ProxyMedia #Collaboration #MediaSync #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
