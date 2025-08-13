import pandas as pd, numpy as np, statsmodels.formula.api as smf
from pathlib import Path

# Constantes
DATA_PATH, OUTPUT_XLSX = "Tableau_Brute_Mémoire_log.xlsx", "regressions_multi_categories_v1.xlsx"
COLS = dict(success="succes", obj="objectif_usd", duree="duree", backers="nombre_de_contributeurs",
            pays="localisation_geographique", date="date_limite", categ="categorie")
US_NAME, CATEGORIES_9 = "US", ["Technology","Art","Publishing","Film & Video","Music","Comics","Fashion","Photography","Food"]
MAX_N, MIN_N = 40000, 1000

# Lecture & préparation
df = pd.read_excel(DATA_PATH)
df.columns = [c.strip().lower().replace("\n","_").replace(" ","_") for c in df.columns]
if df[COLS["success"]].dtype == object:
    df[COLS["success"]] = df[COLS["success"]].map({"successful":1,"failed":0}).fillna(df[COLS["success"]])
for c in [COLS["success"], COLS["obj"], COLS["duree"], COLS["backers"], COLS["date"]]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df[(df[COLS["success"]].isin([0,1])) & (df[COLS["obj"]] > 0)]\
       .dropna(subset=[COLS["duree"], COLS["backers"], COLS["pays"], COLS["categ"], COLS["date"]])
df["annee"] = df[COLS["date"]].astype(int)
df["us_dummy"] = (df[COLS["pays"]] == US_NAME).astype(int)
df["log_objectif_usd"] = np.log(df[COLS["obj"]])
top24 = df[COLS["pays"]].value_counts().head(24).index

# Fonctions
stars = lambda p: "***" if p<.001 else "**" if p<.01 else "*" if p<.05 else ""
fmt_cell = lambda b,se,p: "/" if any(pd.isna(x) for x in [b,se,p]) else f"{b:.3f}{stars(p)}\n({se:.3f})"
def fit_logit(formula, data):
    try: return smf.logit(formula, data).fit(disp=0, maxiter=100)
    except: return smf.logit(formula, data).fit_regularized(method="l1", alpha=0.01, disp=0)

# Régressions par catégorie
results, footer = {}, {}
for cat in [c for c in CATEGORIES_9 if c in df[COLS["categ"]].unique()]:
    sub = df[(df[COLS["categ"]] == cat) & (df[COLS["pays"]].isin(top24))]
    if len(sub) < MIN_N or sub[COLS["success"]].nunique() < 2: continue
    if MAX_N and len(sub) > MAX_N: sub = sub.sample(MAX_N, random_state=42)
    f = f"{COLS['success']} ~ log_objectif_usd + {COLS['duree']} + {COLS['backers']} + C({COLS['pays']}, Treatment(reference='{US_NAME}')) + C(annee)"
    res = fit_logit(f, sub); results[cat] = res
    llr, llnull, llf = getattr(res, "llr", np.nan), getattr(res, "llnull", np.nan), getattr(res, "llf", np.nan)
    footer[cat] = {"Year FE":"Yes","Obs":int(getattr(res,"nobs",len(sub))),
                   "chi2 (LR)":llr, "p-value (LR)":getattr(res,"llr_pvalue",np.nan),
                   "Pseudo R²": (1 - llf/llnull) if pd.notnull(llnull) and llnull!=0 else np.nan}

# Tableau principal
rows = ["log_objectif_usd", COLS["duree"], COLS["backers"]] + [p for p in top24 if p != US_NAME] + ["const"]
tab = pd.DataFrame(index=rows, columns=results.keys())
for cat, res in results.items():
    for v in ["log_objectif_usd", COLS["duree"], COLS["backers"]]:
        tab.loc[v,cat] = fmt_cell(res.params.get(v), res.bse.get(v), res.pvalues.get(v))
    for p in top24[top24 != US_NAME]:
        term = f"C({COLS['pays']}, Treatment(reference='{US_NAME}'))[T.{p}]"
        tab.loc[p,cat] = fmt_cell(res.params.get(term), res.bse.get(term), res.pvalues.get(term))
    tab.loc["const",cat] = fmt_cell(res.params.get("Intercept"), res.bse.get("Intercept"), res.pvalues.get("Intercept"))

# Descriptifs
sel = df[df[COLS["categ"]].isin(results.keys())].copy()
desc = sel.groupby(COLS["categ"]).agg(N=(COLS["success"],"size"), success_rate=(COLS["success"],"mean"),
    log_objectif_usd_mean=("log_objectif_usd","mean"), log_objectif_usd_sd=("log_objectif_usd","std"),
    duree_mean=(COLS["duree"],"mean"), duree_sd=(COLS["duree"],"std"),
    backers_mean=(COLS["backers"],"mean"), backers_sd=(COLS["backers"],"std"),
    us_share=("us_dummy","mean")).sort_values("N",ascending=False)

# Export Excel
with pd.ExcelWriter(Path(OUTPUT_XLSX), engine="openpyxl") as w:
    tab.to_excel(w, "Tableau principal")
    pd.DataFrame(footer).T.to_excel(w, "Footer")
    desc.to_excel(w, "Descriptifs")

print(f"Fichier généré : {Path(OUTPUT_XLSX).resolve()}")
