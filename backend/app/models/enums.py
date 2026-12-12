from enum import Enum

class UnidadeType(str, Enum):
    UN = "UN"
    CX = "CX"
    PCT = "PCT"
    PAR = "PAR"
    KG = "KG"
    G = "G"
    L = "L"
    ML = "ML"
    JG = "JG"
    RL = "RL"
    SC = "SC"
    KIT = "KIT"
    M = "M"
    DZ = "DZ"
    
class RetiradaStatus(str, Enum):
    EMITIDA = "EMITIDA"
    ASSINADA = "ASSINADA"
    BAIXADA = "BAIXADA"