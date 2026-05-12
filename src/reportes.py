def convertir_df_a_csv(df):
    """
    Convierte un DataFrame a CSV codificado en UTF-8.
    """
    return df.to_csv(index=False).encode("utf-8")
