"""照合済み入力からMONOの作業ツリーと検証用パッケージを再構築する。"""
import argparse
import csv
import hashlib
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def build(manifest, source, stock, output, workspace):
    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        rows = [row for row in csv.DictReader(stream, delimiter="\t") if row["package_sha256"]]
    filenames = {row["path"] for row in rows}
    if len(filenames) != len(rows) or not {"name.txt", "version.txt"} <= filenames:
        raise ValueError("台帳の必須項目またはパスが不正です")
    if workspace and workspace.exists():
        raise FileExistsError("展開先には存在しないディレクトリを指定してください")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        staging = Path(temp)
        tree = staging / "MONO"
        package = staging / "MONO.muxthm"
        with ZipFile(package, "w") as archive:
            for row in sorted(rows, key=lambda row: row["path"]):
                name = row["path"]
                path = PurePosixPath(name)
                if path.is_absolute() or ".." in path.parts or name != path.as_posix() or any(c in name for c in "\\:"):
                    raise ValueError(f"台帳の相対パスが不正です {name}")
                base = stock if stock and row["classification"] == "stock-identical" else source
                data = (base / path).read_bytes()
                if hashlib.sha256(data).hexdigest() != row["input_sha256"]:
                    raise ValueError(f"入力ハッシュ不一致 {name}")
                if name == "name.txt":
                    data = b"MONO\n"
                if hashlib.sha256(data).hexdigest() != row["package_sha256"]:
                    raise ValueError(f"出力ハッシュ不一致 {name}")
                if workspace:
                    dest = tree / path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(data)
                archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
        with ZipFile(package) as archive:
            if archive.testzip() is not None:
                raise ValueError("パッケージの整合性検証に失敗しました")
        if workspace:
            workspace.parent.mkdir(parents=True, exist_ok=True)
            tree.rename(workspace)
        package.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="検証済みの現行MONOバックアップ")
    parser.add_argument("--stock", type=Path, help="同一ビルドの公式MustardOSテーマ")
    parser.add_argument("--manifest", type=Path, default=Path(__file__).resolve().parents[1] / "manifests/mono-640.tsv")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workspace", type=Path, help="新しいMONO作業ディレクトリ")
    args = parser.parse_args()
    build(args.manifest, args.source, args.stock, args.output, args.workspace)


if __name__ == "__main__":
    main()
