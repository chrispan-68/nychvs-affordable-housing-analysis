import pandas as pd
from statsmodels.stats.weightstats import DescrStatsW


# a map from household size to the AMI snapshotted from:
# https://web.archive.org/web/20230721185245/https://www.nyc.gov/site/hpd/services-and-information/area-median-income.page
# for households > 8 people, the methodology follows: https://www.huduser.gov/portal/datasets/il/il23/IncomeLimitsMethodology-FY23.pdf
AMI_2023 = {
    1: 98900,
    2: 113000,
    3: 127100,
    4: 141200,
    5: 152500,
    6: 163800,
    7: 175100,
    8: 186400,
    9: 197680,
    10: 208976,
    11: 220272,
    12: 231568,
    13: 242864,
    14: 254160,
    15: 265456,
    16: 276752,
    17: 288048,
    18: 299344,
    19: 310640,
    20: 321936,
}

# via methodology in: https://www.law.cornell.edu/uscode/text/26/42
AMI_2023_BY_BEDROOM = {
    0: 98900,
    1: 105950,
    2: 127100,
    3: 146850,
    4: 163800,
    5: 180750,
    6: 197680
}


# summarizing a column within each group. Special casework for categorical vs numerical
def groupby_summary(df, group_col, summary_col, weight_col="FW"):
    df = df.dropna(subset=[summary_col, weight_col])
    df = df.loc[df[weight_col] > 0]

    # Numerical summary column
    if pd.api.types.is_numeric_dtype(df[summary_col]):

        def weighted_summary(g):
            x = g[summary_col]
            w = g[weight_col]

            stats = DescrStatsW(x, weights=w, ddof=1)
            q = stats.quantile([0.25, 0.50, 0.75], return_pandas=False)

            return pd.Series({
                "count": w.sum(),
                "mean": stats.mean,
                "std": stats.std,
                "SEM": stats.std_mean,
                "min": x.min(),
                "25%": q[0],
                "50%": q[1],
                "75%": q[2],
                "max": x.max(),
            })

        return (
            df.groupby(group_col, observed=True)[[summary_col, weight_col]]
            .apply(weighted_summary)
        )

    # Categorical summary column
    else:
        counts = (
            df.groupby([group_col, summary_col], observed=False)[weight_col]
            .sum()
            .unstack(fill_value=0)
        )

        return counts.div(counts.sum(axis=1), axis=0)