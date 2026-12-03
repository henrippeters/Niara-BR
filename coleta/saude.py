"""Registra a saúde operacional das coleções públicas. Executado no Niara-BR."""
import datetime as dt
import json
import urllib.request
from pathlib import Path

OWNER = "henrippeters"
WORKFLOWS = {
    "BC-BR": ("conferir.yml", 6), "CVM-BR": ("conferir.yml", 36),
    "RFB": ("indice.yml", 6),
    **{repo: ("fontes.yml", 36) for repo in (
        "Teoria-do-Direito---BR", "Direito-Publico---BR", "Direito-Privado---BR",
        "Direitos-Especiais---BR", "Digital-Econ-mico---BR", "CF-EUA", "FED-USA", "SEC-EUA")},
}

def last(repo, workflow, params):
    url = f"https://api.github.com/repos/{OWNER}/{repo}/actions/workflows/{workflow}/runs?branch=main&per_page=1&{params}"
    req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"Niara-BR public catalog"})
    with urllib.request.urlopen(req, timeout=30) as response:
        rows = json.load(response)["workflow_runs"]
    if not rows: return None
    row = rows[0]
    return {key:row[key] for key in ("event","created_at","status","conclusion","html_url")}

def main():
    now = dt.datetime.now(dt.timezone.utc)
    notes = []
    for repo, (workflow, hours) in WORKFLOWS.items():
        entry = {"repositorio":repo}
        try:
            run = last(repo, workflow, "event=schedule&status=success")
            entry["ultimo_sucesso_agendado"] = run
            entry["ultima_execucao"] = last(repo, workflow, "")
            entry["situacao"] = "sem_disparo_agendado_com_sucesso"
            if run:
                elapsed = now - dt.datetime.fromisoformat(run["created_at"].replace("Z","+00:00"))
                entry["situacao"] = "horario_atrasado" if elapsed > dt.timedelta(hours=hours) else "horario_verificado"
        except (OSError, KeyError, ValueError) as error:
            entry.update(situacao="consulta_indisponivel", erro=str(error))
        notes.append(entry)
    path = Path("auditoria-pre-mainnet/saude-operacional.json")
    path.write_text(json.dumps({"consulta":now.isoformat(),"colecoes":notes}, ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    print({r["repositorio"]:r["situacao"] for r in notes})
if __name__ == "__main__": main()
