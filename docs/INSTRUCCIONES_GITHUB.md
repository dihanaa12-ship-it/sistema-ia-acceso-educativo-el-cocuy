# Instrucciones para subir el proyecto a GitHub

## Opción 1: Subir desde la página de GitHub

1. Ingresa a tu cuenta de GitHub.
2. Haz clic en **New repository**.
3. Nombre recomendado del repositorio:

```text
sistema-ia-acceso-educativo-el-cocuy
```

4. En descripción escribe:

```text
Prototipo funcional basado en inteligencia artificial para analizar el acceso a servicios educativos en El Cocuy, Boyacá.
```

5. Selecciona la opción **Public** o **Private**, según indique el tutor.
6. No marques la opción de crear README, porque el proyecto ya incluye uno.
7. Crea el repositorio.
8. Sube todos los archivos de esta carpeta usando la opción **Upload files**.
9. Confirma la carga con **Commit changes**.

## Opción 2: Subir usando Git desde el computador

Abre una terminal dentro de la carpeta del proyecto y ejecuta:

```bash
git init
git add .
git commit -m "Primer commit prototipo funcional Fase 4"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/sistema-ia-acceso-educativo-el-cocuy.git
git push -u origin main
```

Reemplaza `TU-USUARIO` por tu usuario real de GitHub.

## Dar acceso al tutor

Si el repositorio es privado, debes agregar al tutor como colaborador desde la configuración del repositorio.

Ruta general:

```text
Settings > Collaborators > Add people
```

Luego agregas el usuario o correo del tutor.

## Qué enlace pegar en el documento maestro

Debes pegar el enlace principal del repositorio, por ejemplo:

```text
https://github.com/TU-USUARIO/sistema-ia-acceso-educativo-el-cocuy
```

## Comando para ejecutar el prototipo

```bash
streamlit run app.py
```
