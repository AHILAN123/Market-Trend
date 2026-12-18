import csv,sys
import rows_bain, rows_kpmg, rows_nvca, rows_misc1, rows_ey, rows_misc2
out=sys.argv[1]
H="series_id,series_name,geography,period,value,unit,status,source_title,source_org,source_url,source_grade,access_date,notes".split(",")
with open(out,"w",newline="") as f:
    w=csv.writer(f); w.writerow(H); w.writerows(rows_bain.rows)
print(len(rows_bain.rows))
