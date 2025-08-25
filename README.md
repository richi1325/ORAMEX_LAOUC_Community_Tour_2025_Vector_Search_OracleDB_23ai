# Vector Search in Oracle DataBase.
> By: <a href="mailto:ricardo.mendoza@oracle.com">Jose Ricardo Mendoza Villar</a>

This repository contains a code snippet for embbed images using OCI GenAI Embedding Service & Autonomous DataBase (ADB) 23ai, presents in ORAMEX LAOUC Community Tour 2025.

## Prerequisites:
- Create ADB and execute DDL `sql/init.sql`, create a wallet and download copy the wallet files in the folder `wallet/`.
  
- Create a file with the same format that `.env.EXAMPLE` but only called `.env` with the connection to database and credentials for OCI.
  
- Create a Oracle API Signing Key, this generates to files `config` and `key.pem`, that you must place in `.oci` folder (Documentation: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/apisigningkey.htm)

## Execution:
```bash
$ python -m venv env
$ source env/bin/activate
$ pip install -r requirements.txt
$ python main.py
```

## References:
Image of `assets/house1.jpg` by <a href="https://pixabay.com/users/schwoaze-4023294/?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=3386450">Sabine</a> from <a href="https://pixabay.com//?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=3386450">Pixabay</a>

Image of `assets/house2.jpg`  by <a href="https://pixabay.com/users/bru-no-1161770/?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=4478424">Bruno</a> from <a href="https://pixabay.com//?utm_source=link-attribution&utm_medium=referral&utm_campaign=image&utm_content=4478424">Pixabay</a>