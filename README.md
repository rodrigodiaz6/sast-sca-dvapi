# Análisis SAST de DVAPI con SonarQube

- **Repositorio:** https://github.com/payatu/DVAPI.git
- **Commit analizado:** `bde30d295aa8bc7f5516396fbae19d9630c11600`
- **Autores:** Rodrigo Díaz Guerra Fermín, Athenea Martín Moreno, Víctor Anizar Morales

## Contenido
| Carpeta | Versión | Proyecto SonarQube |
|---|---|---|
| `DVAPI_backup/` | **A0**: código original sin modificar | `DAS_SonarQube` |
| `DVAPI/` | **A1**: primeros cambios (correcciones de "Hackea tu propia API insegura") | `Das_SonarQubeSec` |
| `DVAPI_A2/` | **A2**: correcciones guiadas por SonarQube (modificada, separada de las anteriores) | `DAS_SonarQube_A2` |
| `resultados/` | `sonarqube_issues.csv` (A0), `sonarqube_issuesSec.csv` (A1), `sonarqube_issuesA2.csv` (A2), JSON, `Das_SonarQube.pdf` (paneles), `contar_incidencias.py` | |

## Entorno
SonarQube Community Build v26.11.0.134175 (Docker `sonarqube:latest`), SonarScanner para NPM `@sonar/scan` 5.1.0 (Java 21), Docker Engine 29.9.3, Docker Desktop 4.100.1 (Windows).

## Reproducir el análisis
1. Servidor: `docker run -d --name sonarqube -p 9000:9000 sonarqube:latest` → http://localhost:9000 (cambiar la contraseña inicial y crear un token global).
2. Exportar el token:
   - PowerShell: `$env:SONAR_TOKEN = "<token>"`
   - Linux/Mac: `export SONAR_TOKEN=<token>`
3. En la raíz de cada carpeta (en PowerShell usar `sonar-scanner-npm.cmd` y entrecomillar cada argumento):
   - A0 (`DVAPI_backup/`): `sonar-scanner-npm.cmd "-Dsonar.host.url=http://localhost:9000" "-Dsonar.token=$env:SONAR_TOKEN" "-Dsonar.projectKey=DAS_SonarQube"`
   - A1 (`DVAPI/`): igual con `-Dsonar.projectKey=Das_SonarQubeSec`
   - A2 (`DVAPI_A2/`): igual con `-Dsonar.projectKey=DAS_SonarQube_A2`
4. Exportar incidencias: `GET /api/issues/search?componentKeys=<clave>&ps=500&p=<n>` y guardar como CSV.
5. Recuentos: `python resultados/contar_incidencias.py resultados/sonarqube_issues.csv resultados/sonarqube_issuesSec.csv resultados/sonarqube_issuesA2.csv`

## Ejecutar A2
`cd DVAPI_A2 && docker compose up --build` (si hay conflicto con el contenedor `mongodb`, ejecutar antes `docker compose down` en la carpeta anterior). Pruebas funcionales: ver Tabla 4 de la memoria.

---
# Parte 2: SCA con Snyk Open Source
