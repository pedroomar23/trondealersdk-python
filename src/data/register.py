# Register Request and Response 
# json 

import this
import json 
from dataclasses import dataclass

@dataclass
class RegisterReq: 
    name: str 
    webhook_url: str 
    webhook_secret: str 
    payout_method: str 
    sweep_wallet_evm: str 
    sweep_wallet_tron: str 

    def __init___(name, webhook_url, webhook_secret, payout_method, sweep_wallet_evm, sweep_wallet_tron): 
        this.name = name 
        this.webhook_url = webhook_url
        this.webhook_secret = webhook_secret
        this.payout_method = payout_method
        this.sweep_wallet_evm = sweep_wallet_evm
        this.seep_wallet_tron = sweep_wallet_tron

    @classmethod
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            jsonData["name"],
            jsonData["webhook_url"],
            jsonData["webhook_secret"],
            jsonData["payout_method"],
            jsonData["sweep_wallet_evn"],
            jsonData["sweep_wallet_tron"]
        )

@dataclass
class RegisterResp: 
    success: bool
    client: Client

    def __init__(success, client):
        this.success = success
        this.client = client
    
    @dataclass
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            jsonData["success"],
            jsonData["client"]
        )

class Client: 
    id: str 
    name: str 
    apy_key: str 
    webhook_url: str 
    min_confirmations: None 
    sweep_wallet_evm: str 
    sweep_wallet_tron: str 
    payout_method: str 
    qvapay_account: None 
    zelle_account: None 
    is_Active: bool 
    created_at: str 

    def __init__(id, name, api_key, webhook_url, min_confirmations, sweep_wallet_evm, sweep_wallet_tron, payout_method, qvapay_account, zelle_account, isActive, created_at):
        this.id = id 
        this.name = name 
        this.api_key = api_key
        this.webhook_url = webhook_url
        this.min_confirmations = min_confirmations
        this.sweep_wallet_evm = sweep_wallet_evm
        this.sweep_wallet_tron = sweep_wallet_tron
        this.payout_method = payout_method
        this.qvapay_account = qvapay_account
        this.zelle_account = zelle_account
        this.created_at = created_at
    
    @classmethod
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            jsonData["id"],
            jsonData["name"],
            jsonData["api_key"],
            jsonData["webhook_url"],
            jsonData["min_confirmation"],
            jsonData["sweep_wallet_evm"],
            jsonData["sweep_wallet_tron"],
            jsonData["payout_method"],
            jsonData["qvapay_account"],
            jsonData["zelle_account"],
            jsonData["created-at"]
        )
