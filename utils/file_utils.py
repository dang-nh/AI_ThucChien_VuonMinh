import os
import shutil
import json
from datetime import datetime
import glob

def create_project_structure(base_dir="competition_project"):
    dirs = [
        "scripts",
        "prompts",
        "outputs/images",
        "outputs/audio",
        "outputs/video",
        "outputs/final",
        "assets/fonts",
        "assets/templates",
        "assets/references",
        "logs",
        "temp",
        "backups"
    ]
    
    for dir_path in dirs:
        full_path = os.path.join(base_dir, dir_path)
        os.makedirs(full_path, exist_ok=True)
        print(f"✅ Created: {full_path}")
    
    readme = os.path.join(base_dir, "README.md")
    with open(readme, 'w', encoding='utf-8') as f:
        f.write(f"# {base_dir}\n\nCreated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    print(f"\n✅ Project structure created: {base_dir}")
    return base_dir

def save_metadata(output_path, metadata):
    meta_path = output_path + ".meta.json"
    
    if 'created_at' not in metadata:
        metadata['created_at'] = datetime.now().isoformat()
    
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    print(f"💾 Saved metadata: {meta_path}")
    return meta_path

def load_metadata(file_path):
    meta_path = file_path + ".meta.json"
    
    if not os.path.exists(meta_path):
        return None
    
    with open(meta_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def log_activity(activity, log_file="logs/activity.log", level="INFO"):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{level}] {activity}\n"
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)
    
    if level in ["ERROR", "WARNING"]:
        print(f"⚠️  {log_entry.strip()}")
    else:
        print(log_entry.strip())

def backup_files(source_dir, backup_dir=None, compress=False):
    if not backup_dir:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = f"backup_{timestamp}"
    
    if compress:
        shutil.make_archive(backup_dir, 'zip', source_dir)
        print(f"✅ Backed up (compressed): {backup_dir}.zip")
        return backup_dir + ".zip"
    else:
        shutil.copytree(source_dir, backup_dir)
        print(f"✅ Backed up: {backup_dir}")
        return backup_dir

def clean_temp_files(temp_dir="temp", patterns=["*.tmp", "*.cache"]):
    if not os.path.exists(temp_dir):
        print(f"ℹ️  Directory not found: {temp_dir}")
        return 0
    
    count = 0
    for pattern in patterns:
        for file_path in glob.glob(os.path.join(temp_dir, pattern)):
            try:
                os.remove(file_path)
                count += 1
            except Exception as e:
                print(f"❌ Error removing {file_path}: {e}")
    
    if count > 0:
        print(f"🧹 Cleaned {count} temp files from: {temp_dir}")
    
    return count

def list_files_by_extension(directory, extension):
    pattern = os.path.join(directory, f"**/*.{extension}")
    files = glob.glob(pattern, recursive=True)
    return sorted(files)

def get_file_info(file_path):
    if not os.path.exists(file_path):
        return None
    
    stat = os.stat(file_path)
    
    return {
        "path": file_path,
        "name": os.path.basename(file_path),
        "size": stat.st_size,
        "size_mb": round(stat.st_size / (1024 * 1024), 2),
        "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
        "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
        "extension": os.path.splitext(file_path)[1]
    }

def organize_files_by_date(source_dir, dest_dir, date_format="%Y-%m-%d"):
    os.makedirs(dest_dir, exist_ok=True)
    
    moved_count = 0
    
    for file_path in glob.glob(os.path.join(source_dir, "*")):
        if os.path.isfile(file_path):
            mtime = os.path.getmtime(file_path)
            date_str = datetime.fromtimestamp(mtime).strftime(date_format)
            
            date_dir = os.path.join(dest_dir, date_str)
            os.makedirs(date_dir, exist_ok=True)
            
            dest_path = os.path.join(date_dir, os.path.basename(file_path))
            shutil.move(file_path, dest_path)
            moved_count += 1
    
    print(f"📁 Organized {moved_count} files by date in: {dest_dir}")
    return moved_count

def create_manifest(directory, output_file="manifest.json"):
    manifest = {
        "created_at": datetime.now().isoformat(),
        "directory": directory,
        "files": []
    }
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, directory)
            
            file_info = get_file_info(file_path)
            if file_info:
                manifest["files"].append({
                    "path": rel_path,
                    "size": file_info["size"],
                    "modified": file_info["modified"]
                })
    
    manifest["total_files"] = len(manifest["files"])
    manifest["total_size_mb"] = round(sum(f["size"] for f in manifest["files"]) / (1024 * 1024), 2)
    
    output_path = os.path.join(directory, output_file)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    
    print(f"📋 Created manifest: {output_path}")
    print(f"   Files: {manifest['total_files']}, Size: {manifest['total_size_mb']} MB")
    
    return output_path

if __name__ == "__main__":
    print("File Utilities - Ready to use!")
    print("\nAvailable functions:")
    functions = [
        "create_project_structure", "save_metadata", "load_metadata",
        "log_activity", "backup_files", "clean_temp_files",
        "list_files_by_extension", "get_file_info", "organize_files_by_date",
        "create_manifest"
    ]
    for func in functions:
        print(f"  - {func}")

