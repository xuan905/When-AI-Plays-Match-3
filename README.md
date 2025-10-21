
# When AI Plays Match-3

本專案示範以程式/AI 遊玩 Match-3 類型遊戲的實驗或範例程式碼。

## 專案目標

- 提供可重現的示例，展示如何用 Python 建構或驅動 Match-3 類型的遊戲環境。 
- 包含訓練/測試或簡單策略範例，與實驗紀錄與分析說明（若有）。

## 專案結構（範例）

下列為常見的專案目錄建議，請依實際倉庫內容調整：

- `README.md`：專案說明（本檔）。
- `src/`：主要原始碼（遊戲環境、代理程式、訓練/推理程式）。
- `notebooks/`：實驗或資料分析用的 Jupyter Notebook。
- `data/`：靜態資源或測試資料（若有）。
- `tests/`：自動化測試程式。 
- `requirements.txt`：Python 相依套件清單（若使用 pip）。
- `env/` 或 `.venv/`：虛擬環境（通常不建議加入版本控制）。

如果你的倉庫目前沒有上述某些資料夾，請依專案需求建立；上述為常見慣例，用以提升可維護性與協作效率。

## 開發環境與 Python 安裝（Windows 與 macOS）

以下提供在 Windows 與 macOS 上安裝 Python 的常用方法，以及建立虛擬環境與安裝相依的快速步驟。

建議 Python 版本：3.8、3.9、3.10 或 3.11（視專案相依套件的相容性而定）。

### macOS

1. 使用 Homebrew（推薦）

	 - 安裝 Homebrew（如果尚未安裝）：

		 ```bash
		 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
		 ```

	 - 安裝 Python

		 ```bash
		 brew update
		 brew install python
		 ```

	 - 確認安裝結果

		 ```bash
		 python3 --version
		 pip3 --version
		 ```

2. 使用 pyenv（可管理多版本）

	 - 安裝 pyenv（選用）並安裝特定版本：

		 ```bash
		 brew install pyenv
		 pyenv install 3.10.12
		 pyenv global 3.10.12
		 ```

	 - 確認：

		 ```bash
		 python --version
		 ```

### Windows

1. 使用官方安裝程式（推薦）

	 - 前往：https://www.python.org/downloads/windows/ ，下載對應的安裝程式（建議 Python 3.10 或 3.11）。
	 - 執行安裝程式時請勾選「Add Python to PATH」。

2. 使用 Windows 套件管理（如 winget）

	 ```powershell
	 winget install -e --id Python.Python.3
	 ```

3. 確認安裝

	 ```powershell
	 py --version
	 pip --version
	 ```

注意（PowerShell）：若要在 PowerShell 使用 Activate 腳本，可能需調整執行政策：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 建立虛擬環境（跨平台）

在專案根目錄下建立虛擬環境，並啟用後安裝相依：

- macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt  # 若有 requirements.txt
```

- Windows（PowerShell）

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

- Windows（CMD）

```cmd
py -3 -m venv .venv
.\.venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
```

備註：若專案沒有 `requirements.txt`，請依實際套件使用 `pip install <package>`，並可用 `pip freeze > requirements.txt` 產生清單。

## 如何執行（快速上手）

1. 取得程式碼

```bash
git clone <repository-url>
cd "When AI Plays Match-3"
```

2. 建立並啟用虛擬環境（如上「建立虛擬環境」節）

3. 安裝相依套件

```bash
pip install -r requirements.txt
```

4. 執行範例（請依專案實際執行檔或模組調整）

```bash
python -m src.main
```

（若專案使用不同的執行方式，請以實際 `src/` 或 README 其他說明為準。）

## 常見問題（FAQ）

- Q：如何切換 Python 版本？
	- A：macOS 可使用 `pyenv`，Windows 可安裝多個版本並用 `py -3.x` 指定。

- Q：為何無法啟動虛擬環境？
	- A：請確認虛擬環境建立成功且 activation 指令對應於你的 shell（bash/zsh/powershell/cmd），以及系統 PATH 是否包含 Python。

- Q：pip 安裝失敗（編譯錯誤或缺少系統套件）？
	- A：查看錯誤訊息，macOS 常需安裝 Xcode command line tools：

		```bash
		xcode-select --install
		```

## 後續建議

- 若專案會長期維護，建議加入 `requirements.txt` 或 `pyproject.toml`（搭配 Poetry 或 pip-tools）來管理相依。
- 在 `.gitignore` 中排除虛擬環境資料夾（如 `.venv/`、`env/`）。

---

如果你想要，我可以：

1. 根據實際倉庫自動生成或修正 `requirements.txt`（需你提供目前專案的套件資訊或允許執行偵測指令）。
2. 幫你把實際資料夾結構寫入 README（我可以讀取 repo 並填入真實目錄）。

請告訴我要不要把 README 再微調（例如加入執行範例或專案的實際檔案列表）。

## 專案實際檔案結構（自動掃描）

下列為目前倉庫根目錄下的項目（由工具掃描產生）：

- `.venv/`：虛擬環境資料夾（請勿放入版本控制）。
- `1/`、`2/`、`3/`、`4/`、`5/`、`6/`、`7/`、`8/`、`9/`、`10/`、`11/`、`12/`：示例章節或練習用的 Python 腳本目錄（每個資料夾包含多個 `.py` 範例）。
- `README.md`：本說明檔。
- `train_log.csv`：訓練紀錄或日誌範例檔案。

若要我把每個資料夾的檔案清單寫入 README，我可以進一步展開並產生更詳細的目錄樹（包含各檔案簡短說明）。

## 已產生的相依清單

我已掃描專案的 Python 檔案（`.py`），並偵測出常見的第三方套件候選，已建立 `requirements.txt`（未鎖定版本）。請在開發機上檢視與補齊版本號，或提供你的開發環境以便我協助鎖版。

- 建議先檢視 `requirements.txt`，如需我幫忙加入版本號（例如 `numpy==1.26.2`）或測試安裝，我可以在你的虛擬環境中執行。



