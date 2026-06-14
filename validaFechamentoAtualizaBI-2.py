#### VERSÃO ANTIGA ####
import os
import sys
import json
import time
import apiibm
import requests
import pandas as pd
from datetime import datetime
from flask import Flask, request
from msal import ConfidentialClientApplication

sys.path.append(r"C:\rpa\Python")
from Classes.Hangouts.Hangouts.Hangouts import Hangouts
from Classes.Oracle.Oracle.ConectaOracle import ConectaOracle
from Classes.Postgres.Postgres.ConectaPG import ConectaPG
from Classes.ZimbraMailer.ZimbraMailer.Zimbra import ZimbraMailer



# Configurações do Flask
# Dados e-mail
EMAIL_DESTINO = ["guilherme.claumann@COMPANY_NAME.com.br", "nicolas.nasario@COMPANY_NAME.com.br"]

# Dados da Azure
CLIENT_ID = 'REMOVED_FOR_GITHUB' # Passo 5 Manual
CLIENT_SECRET = 'REMOVED_FOR_GITHUB' # Passo 9 Manual
TENANT_ID = "ec9609e5-4edf-4882-91b4-b848e2a21630" # Passo 5 Manual
REDIRECT_URI = "http://localhost:5000/getAToken" # Passo 10 Manual
AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]
TOKEN_FILE = "token_cache.json"

# Dados do Power BI
GROUP_ID = "9190408c-a55f-4982-a113-008b3d9e35a3" # Passo 13 Manual
DATASET_ID = "30b855f7-148f-4107-aada-ff8d85fda868" # Passo 13 Manual


def enviar_alerta_email(assunto, corpo):
    pass # Logica de negocio removida por seguranca corporativa

def atualiza_pbi():
    pass # Logica de negocio removida por seguranca corporativa

def monitorar_refresh(group_id, dataset_id, token, timeout=5400, intervalo=180):
    pass # Logica de negocio removida por seguranca corporativa



def query():
    pass # Logica de negocio removida por seguranca corporativa



def envia_fila_ibm():
    pass # Logica de negocio removida por seguranca corporativa
