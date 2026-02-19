import subprocess
import os
import json

def run_node_plugin(plugin_path, command="run"):

    if not os.path.exists(plugin_path):
        return {"success": False, "error": "Plugin not found"}

    result = subprocess.run(
        ["npm", "run", command],
        cwd=plugin_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    return {
        "success": result.returncode == 0,
        "stdout": result.stdout,
        "stderr": result.stderr
    }
