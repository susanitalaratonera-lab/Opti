"""Creación de un modelo de predicción de series temporales (regresión lineal).

Sigue el anexo de series temporales: características de paso temporal
(paso, hora, día de la semana) y características de retardo (lags).
"""

from dataclasses import dataclass, field

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error


@dataclass
class ResultadoModelo:
    modelo: LinearRegression
    columna_fecha: str
    columna_objetivo: str
    metodo: str
    descripcion: str
    hiperparametros: dict = field(default_factory=dict)
    metricas: dict = field(default_factory=dict)
    n_entrenamiento: int = 0
    n_prueba: int = 0


def cargar_csv(ruta: str) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    if df.empty:
        raise ValueError("El fichero CSV está vacío.")
    return df


def crear_caracteristicas(serie: pd.Series, lags: tuple[int, ...]) -> pd.DataFrame:
    """Devuelve las características de paso temporal y de retardo de la serie."""
    x = pd.DataFrame(index=serie.index)
    x["paso"] = range(len(serie))
    x["hora"] = serie.index.hour + serie.index.minute / 60
    x["dia_semana"] = serie.index.dayofweek
    for lag in lags:
        x[f"lag_{lag}"] = serie.shift(lag)
    return x


def crear_modelo(
    df: pd.DataFrame,
    columna_fecha: str,
    columna_objetivo: str,
    lags: tuple[int, ...] = (1, 12, 288),
    proporcion_prueba: float = 0.2,
) -> ResultadoModelo:
    """Entrena una regresión lineal y la valida con el último tramo de la serie."""
    if columna_fecha == columna_objetivo:
        raise ValueError("La columna de fecha y la columna objetivo deben ser distintas.")
    for col in (columna_fecha, columna_objetivo):
        if col not in df.columns:
            raise ValueError(f"La columna '{col}' no existe en el CSV.")

    if pd.api.types.is_numeric_dtype(df[columna_fecha]):
        raise ValueError(f"La columna '{columna_fecha}' es numérica, no contiene fechas.")
    try:
        fechas = pd.to_datetime(df[columna_fecha])
    except (ValueError, TypeError) as exc:
        raise ValueError(f"La columna '{columna_fecha}' no contiene fechas válidas.") from exc

    serie = pd.to_numeric(df[columna_objetivo], errors="coerce")
    if serie.isna().all():
        raise ValueError(f"La columna '{columna_objetivo}' no es numérica.")
    serie = pd.Series(serie.values, index=fechas).sort_index()

    x = crear_caracteristicas(serie, lags)
    datos = x.assign(objetivo=serie).dropna()
    if len(datos) < 10:
        raise ValueError("No hay suficientes datos para entrenar el modelo.")

    corte = int(len(datos) * (1 - proporcion_prueba))  # división cronológica, sin barajar
    entrenamiento, prueba = datos.iloc[:corte], datos.iloc[corte:]
    columnas_x = list(x.columns)

    modelo = LinearRegression()
    modelo.fit(entrenamiento[columnas_x], entrenamiento["objetivo"])
    prediccion = modelo.predict(prueba[columnas_x])

    return ResultadoModelo(
        modelo=modelo,
        columna_fecha=columna_fecha,
        columna_objetivo=columna_objetivo,
        metodo="Regresión lineal (scikit-learn LinearRegression)",
        descripcion=(
            f"Predice '{columna_objetivo}' a partir de características de paso temporal "
            "(paso, hora del día, día de la semana) y de retardo de la propia serie."
        ),
        hiperparametros={
            "lags (pasos)": ", ".join(map(str, lags)),
            "proporción de prueba": proporcion_prueba,
            "fit_intercept": modelo.fit_intercept,
        },
        metricas={
            "MAE": mean_absolute_error(prueba["objetivo"], prediccion),
            "MAPE (%)": 100 * mean_absolute_percentage_error(prueba["objetivo"], prediccion),
        },
        n_entrenamiento=len(entrenamiento),
        n_prueba=len(prueba),
    )
