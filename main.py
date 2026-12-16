from extract import gerar_intervalo, get_api, return_datas

def main() -> None:
    anos= gerar_intervalo()
    janelas= return_datas(anos)
    registros = get_api(janelas)
    print(f"anos:{len(anos)}")
    print(f"Janelas: {len(janelas)}")
    print(f"registros: {len(registros)}")

if __name__ == "__main__":
    main()

