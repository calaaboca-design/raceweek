"""Wait until GitHub Pages has published one exact commit, then say so.
Usage: python3 tools/wait_for_pages.py [commit]   (default: the commit at HEAD)
Exit code 0 only when the "pages build and deployment" run for that commit finished with success
and its github-pages deployment is marked success. Only then tell anyone the site is live.
Needs the gh command line tool, signed in with access to the repository."""
import json,subprocess,sys,time
REPO="calaaboca-design/raceweek"
sha=sys.argv[1] if len(sys.argv)>1 else subprocess.run(["git","rev-parse","HEAD"],capture_output=True,text=True,check=True).stdout.strip()
def api(path):
    r=subprocess.run(["gh","api",path],capture_output=True,text=True)
    if r.returncode: raise SystemExit(f"gh api {path} failed: {r.stderr.strip()[:200]}")
    return json.loads(r.stdout)
deadline=time.time()+15*60
print("waiting for Pages to publish",sha[:7])
while time.time()<deadline:
    runs=[w for w in api(f"repos/{REPO}/actions/runs?head_sha={sha}&per_page=20")["workflow_runs"] if w["name"]=="pages build and deployment"]
    if runs:
        w=runs[0]
        if w["status"]=="completed":
            if w["conclusion"]!="success": raise SystemExit(f"Pages run for {sha[:7]} ended with: {w['conclusion']} ({w['html_url']})")
            deps=api(f"repos/{REPO}/deployments?sha={sha}&environment=github-pages")
            st=api(f"repos/{REPO}/deployments/{deps[0]['id']}/statuses")[0]["state"] if deps else "missing"
            if st=="success":
                print(f"LIVE: {sha[:7]} published at {w['updated_at']}"); sys.exit(0)
            print("run finished, deployment status:",st)
        else: print("run",w["status"])
    else: print("no Pages run for this commit yet")
    time.sleep(15)
raise SystemExit(f"gave up after 15 minutes: {sha[:7]} is not confirmed live")
