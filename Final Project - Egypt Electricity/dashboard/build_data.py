"""Build dashboard/data.js from the project's feature and sales CSVs."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_JS = Path(__file__).resolve().parent / "data.js"

YEAR = "Fiscal Year"
CAPACITY = "Total Installed Capacity (MW)"
RENEWABLE_SHARE = "Renewable Installed Capacity Share (%)"
GEN_PLANT = "Power Plant / Aggregate"
GENERATED = "Energy Generated (GWh)"
SENT_OUT = "Energy Sent Out (GWh)"
PERF_PLANT = "Power Plant"
NOMINAL_MW = "Nominal Capacity (MW)"
ACTUAL_MW = "Actual Capacity (MW)"
SECTOR_ENERGY = "Electricity sold (GWh)"


def clean_num(val):
    if pd.isna(val):
        return None
    return round(float(val), 4)


def main():
    capacity = pd.read_csv(DATA_DIR / "nominal_actual_features.csv")
    statistics = pd.read_csv(DATA_DIR / "statistics_features.csv")
    sectors = pd.read_csv(DATA_DIR / "eehc_electricity_sales_by_use_2011_2025.csv")

    # 1. Capacity by year
    cap_by_yr = (
        capacity[[YEAR, CAPACITY, RENEWABLE_SHARE]]
        .drop_duplicates()
        .sort_values(YEAR)
        .set_index(YEAR)
    )

    # 2. Domestic sales by year (sum of listed domestic-use sectors)
    sales_by_yr = (
        sectors.groupby(YEAR)[SECTOR_ENERGY]
        .sum()
        .sort_index()
    )

    # 3. Plant statistics (Plant rows only)
    plant_stats = statistics.loc[statistics["Row Type"].eq("Plant")].copy()

    common_years = sorted(
        set(cap_by_yr.index)
        & set(sales_by_yr.index)
        & set(plant_stats[YEAR].unique())
    )
    consumption_years = sorted(sales_by_yr.index.unique())

    # National annual series
    national_by_year = {}
    for y in common_years:
        gen_gwh = plant_stats.loc[plant_stats[YEAR].eq(y), GENERATED].sum(min_count=1)
        sent_gwh = plant_stats.loc[plant_stats[YEAR].eq(y), SENT_OUT].sum(min_count=1)
        national_by_year[y] = {
            "capacity_mw": clean_num(cap_by_yr.loc[y, CAPACITY]),
            "renewable_share_pct": clean_num(cap_by_yr.loc[y, RENEWABLE_SHARE]),
            "domestic_sales_gwh": clean_num(sales_by_yr.loc[y]),
            "generated_gwh": clean_num(gen_gwh),
            "sent_out_gwh": clean_num(sent_gwh),
        }

    # Capacity mix by year & technology
    cap_mix = (
        capacity.groupby([YEAR, "Generation Technology"], as_index=False)
        .agg(
            capacity_mw=(NOMINAL_MW, "sum"),
            renewable=("is_renewable", "first"),
        )
    )
    capacity_mix_by_year = {}
    for y in common_years:
        sub = cap_mix.loc[cap_mix[YEAR].eq(y)]
        capacity_mix_by_year[y] = [
            {
                "tech": row["Generation Technology"],
                "capacity_mw": clean_num(row["capacity_mw"]),
                "renewable": bool(row["renewable"]),
            }
            for _, row in sub.iterrows()
        ]

    technologies = sorted(capacity["Generation Technology"].dropna().unique().tolist())

    # Generation by plant & year
    gen_by_plant_df = (
        plant_stats.groupby([GEN_PLANT, YEAR])[[GENERATED, SENT_OUT]]
        .sum(min_count=1)
        .reset_index()
    )
    gen_plants = sorted(gen_by_plant_df[GEN_PLANT].dropna().unique().tolist())
    generation_by_plant = {}
    for _, row in gen_by_plant_df.iterrows():
        p = row[GEN_PLANT]
        y = row[YEAR]
        generation_by_plant.setdefault(p, {})[y] = {
            "gen": clean_num(row[GENERATED]),
            "sent": clean_num(row[SENT_OUT]),
        }

    # Performance capacity by plant & year
    perf_df = (
        capacity.groupby([PERF_PLANT, YEAR])[[NOMINAL_MW, ACTUAL_MW]]
        .sum(min_count=1)
        .reset_index()
    )
    perf_plants = sorted(perf_df[PERF_PLANT].dropna().unique().tolist())
    performance_by_plant = {}
    for _, row in perf_df.iterrows():
        p = row[PERF_PLANT]
        y = row[YEAR]
        nom = clean_num(row[NOMINAL_MW])
        act = clean_num(row[ACTUAL_MW])
        gap = round(nom - act, 4) if (nom is not None and act is not None) else None
        performance_by_plant.setdefault(p, {})[y] = {
            "nom": nom,
            "act": act,
            "gap": gap,
        }

    # Consumption by year & sector
    consumption_by_year = {}
    for y in consumption_years:
        sub = sectors.loc[sectors[YEAR].eq(y)]
        consumption_by_year[y] = {
            "total_gwh": clean_num(sales_by_yr.loc[y]),
            "sectors": [
                {
                    "use": row["Use"],
                    "gwh": clean_num(row[SECTOR_ENERGY]),
                }
                for _, row in sub.iterrows()
            ],
        }

    payload = {
        "common_years": common_years,
        "consumption_years": consumption_years,
        "technologies": technologies,
        "gen_plants": gen_plants,
        "perf_plants": perf_plants,
        "national_by_year": national_by_year,
        "capacity_mix_by_year": capacity_mix_by_year,
        "generation_by_plant": generation_by_plant,
        "performance_by_plant": performance_by_plant,
        "consumption_by_year": consumption_by_year,
    }

    js_text = "window.DASHBOARD_DATA = " + json.dumps(payload, separators=(",", ":")) + ";\n"
    OUT_JS.write_text(js_text, encoding="utf-8")
    print(f"Wrote {OUT_JS} ({len(js_text):,} bytes)")


if __name__ == "__main__":
    main()
