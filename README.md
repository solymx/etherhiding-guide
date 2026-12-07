# EtherHiding 白話教學

給**完全沒有資安或區塊鏈背景**的人看的 EtherHiding 教學網站（繁體中文）。
作者：**SoL**。

- 網站（部署後）：https://solymx.github.io/etherhiding-guide/
- 技術：Astro 7 + Starlight（內建繁體中文介面與 Pagefind 站內搜尋）
- 部署：GitHub Actions（`withastro/action` → `actions/deploy-pages`）

## 內容

第 0～10 章（由淺入深）＋進階附錄 A～E＋名詞表＋關於本站。每章固定版型：30 秒重點、生活比喻、自繪圖解、正文、名詞卡、三個重點、互動小測驗、來源。

## 本機開發

```bash
npm ci
npm run dev       # http://localhost:4321/etherhiding-guide/
npm run build     # 輸出到 dist/，並建立 Pagefind 搜尋索引
npm run preview
```

## 重新產生圖解

圖解原始檔在 `diagrams/*.mmd`（Mermaid），輸出到 `public/diagrams/*.svg`。
手繪 SVG 在 `public/illustrations/`。

```bash
# 需要 @mermaid-js/mermaid-cli 與一個 Chromium
MMDC=/path/to/mmdc CHROME=/path/to/chrome npm run diagrams
```

## 內容原則

- 只依據 SoL 課程講義與可信公開資料，每章附來源連結；查不到就不寫。
- 只講概念、偵測與防禦；程式碼僅為大幅簡化的虛擬碼，不含可直接用於攻擊的內容。
- 不收錄惡意樣本、不轉載廠商原始圖片、不含 VirusTotal／GTI 情資；IoC 只放少量精選且已去武裝化。

## 授權（待作者確認）

> ⚠️ **尚未定案。** 建議：網站文字與自繪圖解採用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hant)；網站程式碼（設定、元件）可另採 MIT。
> 作者確認後再新增正式 `LICENSE` 檔。引用的第三方報告與商標屬於各自權利人。
