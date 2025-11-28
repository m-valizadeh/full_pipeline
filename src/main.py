from merge import merge_files
from cleaning import clean
from chart import make_bar
from report import create_pdf


df = merge_files("input")
df = clean(df)

df.to_excel("output/merged.xlsx", index=False)

make_bar(df, df.columns[0], "output/chart.png")

create_pdf(
    "output/report.pdf",
    "Automation Report",
    "Generated automatically.",
    "output/chart.png"
)
