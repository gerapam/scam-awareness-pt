DISCLAIMER_PT = (
    "Este {canal} utilizou de forma fraudulenta o nome e/ou logótipo de {empresa}. "
    "A {empresa} não enviou esta comunicação e não tem qualquer relação com esta "
    "tentativa de fraude. O autor real é desconhecido e está a ser identificado como um golpe."
)


def render_disclaimer(empresa: str, canal: str = "SMS/email") -> str:
    return DISCLAIMER_PT.format(empresa=empresa, canal=canal)
