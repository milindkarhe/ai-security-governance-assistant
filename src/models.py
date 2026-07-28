from dataclasses import dataclass
from typing import List


@dataclass
class Owner:
    business: str
    technical: str


@dataclass
class Deployment:
    cloud: str
    kubernetes: str
    internet_facing: bool


@dataclass
class Technology:
    frontend: List[str]
    backend: List[str]
    database: List[str]
    cache: List[str]


@dataclass
class Authentication:
    identity_provider: List[str]
    methods: List[str]


@dataclass
class Application:
    name: str
    description: str
    owner: Owner
    business_criticality: str
    deployment: Deployment
    technology: Technology
    authentication: Authentication
    sensitive_data: List[str]
    external_integrations: List[str]
    environments: List[str]
