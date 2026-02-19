from telegram import Update
from telegram.ext import ContextTypes

import os
import subprocess
import shutil
import tempfile
import asyncio
import time
import re
import json

from app.config import OWNER_ID


def is_owner(user_id: int):
    return user_id == OWNER_ID


async def integrate_repo(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not is_owner(update.effective_user.id):
        return

    if not context.args:
        await update.message.reply_text("❌ Repo linki gir.")
        return

    repo_url = context.args[0]
    temp_dir = tempfile.mkdtemp()
    start_time = time.time()

    progress_msg = await update.message.reply_text("🚀 Entegrasyon başlatıldı...")

    def elapsed():
        return int(time.time() - start_time)

    try:
        # ---------------- CLONE ----------------
        await progress_msg.edit_text("📥 Repo klonlanıyor...")

        clone = await asyncio.to_thread(
            subprocess.run,
            ["git", "clone", "--depth", "1", repo_url, temp_dir],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        if clone.returncode != 0:
            await progress_msg.edit_text("❌ Clone başarısız.")
            return

        await progress_msg.edit_text(f"✅ Clone tamamlandı ({elapsed()}s)")

        has_requirements = os.path.exists(os.path.join(temp_dir, "requirements.txt"))
        has_pyproject = os.path.exists(os.path.join(temp_dir, "pyproject.toml"))
        has_package_json = os.path.exists(os.path.join(temp_dir, "package.json"))

        # ---------------- PYTHON ----------------
        if has_requirements or has_pyproject:

            await progress_msg.edit_text("🐍 Python repo tespit edildi.")

            await asyncio.to_thread(
                subprocess.run,
                ["pip", "install", "pytest", "pytest-asyncio", "coverage"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )

            if has_requirements:
                await asyncio.to_thread(
                    subprocess.run,
                    ["pip", "install", "-r", "requirements.txt"],
                    cwd=temp_dir,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )

            await progress_msg.edit_text("🧪 Testler çalışıyor...")

            test = await asyncio.to_thread(
                subprocess.run,
                ["pytest", "-q"],
                cwd=temp_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                env={**os.environ, "PYTHONPATH": temp_dir}
            )

            if test.returncode != 0:
                await progress_msg.edit_text(
                    f"❌ TEST FAIL\n\n{test.stdout[-1500:]}"
                )
                return

            await progress_msg.edit_text("✅ Python testleri başarılı 🚀")

        # ---------------- NODE ----------------
        elif has_package_json:

            await progress_msg.edit_text("🟢 NodeJS repo tespit edildi.")

            use_pnpm = os.path.exists(os.path.join(temp_dir, "pnpm-lock.yaml"))
            package_manager = "pnpm" if use_pnpm else "npm"

            await progress_msg.edit_text(f"📦 {package_manager} install çalışıyor...")

            install = await asyncio.to_thread(
                subprocess.run,
                [package_manager, "install"],
                cwd=temp_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=600
            )

            if install.returncode != 0:
                await progress_msg.edit_text("❌ Dependency install başarısız.")
                return

            await progress_msg.edit_text("🧪 Node testleri çalışıyor...")

            test = await asyncio.to_thread(
                subprocess.run,
                [package_manager, "run", "test"],
                cwd=temp_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=600
            )

            if test.returncode != 0:
                await progress_msg.edit_text(
                    f"❌ NODE TEST FAIL\n\n{test.stdout[-1500:]}"
                )
                return

            await progress_msg.edit_text("✅ Node monorepo testleri başarılı 🚀")

        else:
            await progress_msg.edit_text("⚠️ Repo tipi tespit edilemedi.")
            return

        # ---------------- MODÜL OLARAK BAĞLA ----------------

        os.makedirs("external_modules", exist_ok=True)

        repo_name = os.path.basename(repo_url.rstrip("/")).replace(".git", "")
        target_path = os.path.join("external_modules", repo_name)

        shutil.move(temp_dir, target_path)

        registry_path = "plugin_registry.json"
        plugins = []

        if os.path.exists(registry_path):
            with open(registry_path, "r") as f:
                plugins = json.load(f)

        plugins.append({
            "name": repo_name,
            "path": target_path
        })

        with open(registry_path, "w") as f:
            json.dump(plugins, f, indent=2)

        await progress_msg.edit_text(
            f"✅ Repo modül olarak entegre edildi 🚀\n"
            f"📁 external_modules/{repo_name}\n"
            f"⏱ Süre: {elapsed()}s"
        )

        return

    except Exception as e:
        await progress_msg.edit_text(f"❌ Hata: {str(e)}")

    finally:
        # Eğer modül olarak taşınmadıysa temp temizle
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
