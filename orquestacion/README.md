# Orquestación

Un agente, un cliente. Los datos de la gente se quedan en el codespace, no en git.

```
orquestacion/
├── plantillas/          molde de la terminal
├── entradas/            lo que llena el recolector (no se commitea)
├── clientes/<slug>/     la arma scripts/nueva_terminal.sh (no se commitea)
└── recolector/          clasifica entradas y escribe la carpeta mínima
```

Terminal nueva, sin CSV:

```bash
bash scripts/nueva_terminal.sh <slug> "giro, oferta, qué material hay"
```

Si ya hay `entradas/conversaciones.csv` y `entradas/glimmer.csv` (cópialos de `plantillas/`, no les cambies las columnas):

```bash
python3 orquestacion/recolector/recolector.py
```

Eso escribe `CUBETAS.md` y `clientes/<slug>/`. Los dos están en `.gitignore`.

Nada sale a un cliente desde aquí. GPU solo con el sí de Carlos. Al cerrar: `bash scripts/limpiar.sh`.
