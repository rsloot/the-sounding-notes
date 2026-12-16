# Print FRED series titles (from the series page <title>) to confirm what an ID is. Usage: title.py ID...
import sys,subprocess,re,html
for sid in sys.argv[1:]:
    t=subprocess.run(['curl','-sL','-m','30',f'https://fred.stlouisfed.org/series/{sid}'],capture_output=True).stdout.decode('utf-8','replace')
    m=re.search(r'<title>(.*?)</title>',t,re.S)
    print(sid,'|',html.unescape(m.group(1).strip()) if m else 'NA')
