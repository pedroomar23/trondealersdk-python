# Register Request and Response 
# json 

import json 
class RegisterReq: 
    name: str 
    webhook_url: str 
    webhook_secret: str 
    payout_method: str 
    sweep_wallet_evm: str 
    sweep_wallet_tron: str 

    def __init__(self, name: str, webhook_url: str, webhook_secret: str, payout_method: str, sweep_wallet_evm: str, sweep_wallet_tron: str): 
        self.name = name 
        self.webhook_url = webhook_url
        self.webhook_secret = webhook_secret
        self.payout_method = payout_method
        self.sweep_wallet_evm = sweep_wallet_evm
        self.seep_wallet_tron = sweep_wallet_tron

    @classmethod
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            name=jsonData["name"],
            webhook_url=jsonData["webhook_url"],
            webhook_secret=jsonData["webhook_secret"],
            payout_method=jsonData["payout_method"],
            sweep_wallet_evm=jsonData["sweep_wallet_evn"],
            sweep_wallet_tron=jsonData["sweep_wallet_tron"]
        )

class RegisterResp: 
    success: bool
    client: Client

    def __init__(self, success: bool, client: Client):
        self.success = success
        self.client = client
    
    @classmethod
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            success=jsonData["success"],
            client=jsonData["client"]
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

    def __init__(self, id: str, name: str, api_key: str, webhook_url: str, min_confirmations: str, sweep_wallet_evm: str, sweep_wallet_tron: str, payout_method: str, qvapay_account: str, zelle_account: str, isActive, created_at: str):
        self.id = id 
        self.name = name 
        self.api_key = api_key
        self.webhook_url = webhook_url
        self.min_confirmations = min_confirmations
        self.sweep_wallet_evm = sweep_wallet_evm
        self.sweep_wallet_tron = sweep_wallet_tron
        self.payout_method = payout_method
        self.qvapay_account = qvapay_account
        self.zelle_account = zelle_account
        self.created_at = created_at
    
    @classmethod
    def __fromJson__(cls, jsonString):
        jsonData = json.loads(jsonString)
        return cls(
            id=jsonData["id"],
            name=jsonData["name"],
            api_key=jsonData["api_key"],
            webhook_url=jsonData["webhook_url"],
            min_confirmations=jsonData["min_confirmation"],
            sweep_wallet_evm=jsonData["sweep_wallet_evm"],
            sweep_wallet_tron=jsonData["sweep_wallet_tron"],
            payout_method=jsonData["payout_method"],
            qvapay_account=jsonData["qvapay_account"],
            zelle_account=jsonData["zelle_account"],
            created_at=jsonData["created-at"]
        )
