
import csv
import json

campos = [
    "no_entidade", "co_entidade", "no_uf", "sg_uf", "co_uf",
    "no_municipio", "co_municipio", "no_mesorregiao",
    "co_mesorregiao", "no_microrregiao", "co_microrregiao",
    "nu_ano_censo", "no_regiao", "co_regiao", "qt_mat_bas",
    "qt_mat_inf", "qt_mat_fund", "qt_mat_med", "qt_mat_prof",
    "qt_mat_eja", "qt_mat_esp"
]

matriculas = {}

with open("dados/Tabela_Matricula_2025_V2.csv",
          encoding="latin-1") as arquivo:

    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        codigo = linha["CO_ENTIDADE"]
        matriculas[codigo] = linha


instituicoes = []

with open("dados/Tabela_Escola_2025_V2.csv",
          encoding="latin-1") as arquivo:

    leitor = csv.DictReader(arquivo, delimiter=";")

    for escola in leitor:
        if escola["CO_UF"] == "25":
            codigo = escola["CO_ENTIDADE"]
            matricula = matriculas.get(codigo, {})
            registro = {}

            for campo in campos:
                valor = escola.get(campo.upper())
                if valor is None:
                    valor = matricula.get(campo.upper())

                if valor is not None and valor != "":
                    try:
                        valor = int(valor)
                    except ValueError:
                        pass

                registro[campo] = valor

            instituicoes.append(registro)

with open("instituicoes_pb_2025.json", "w",
          encoding="utf-8") as arquivo:

    json.dump(instituicoes, arquivo,
              ensure_ascii=False, indent=4)

print("ta na mao")
print("deu", len(instituicoes), " reais")
