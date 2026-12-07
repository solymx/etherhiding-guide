// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitHub Pages：https://solymx.github.io/etherhiding-guide/
export default defineConfig({
  site: 'https://solymx.github.io',
  base: '/etherhiding-guide',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'EtherHiding 白話教學',
      description: '給完全沒有資安或區塊鏈背景的人：看懂「把惡意程式藏在區塊鏈上」的 EtherHiding 攻擊手法，以及怎麼防。',
      defaultLocale: 'root',
      locales: {
        root: { label: '繁體中文', lang: 'zh-TW' },
      },
      customCss: ['./src/styles/custom.css'],
      lastUpdated: false,
      pagination: true,
      credits: false,
      head: [
        { tag: 'meta', attrs: { name: 'author', content: 'SoL' } },
      ],
      sidebar: [
        { label: '開始', items: [
          { label: '第 0 章　歡迎與學習地圖', slug: 'ch00-start' },
        ]},
        { label: '基礎觀念', items: [
          { label: '第 1 章　網站被入侵是怎麼回事？', slug: 'ch01-website-compromise' },
          { label: '第 2 章　區塊鏈與智慧合約白話版', slug: 'ch02-blockchain-basics' },
          { label: '補充：eth_call 詳解與使用', slug: 'eth-call' },
          { label: '補充：中心化的 RPC 是什麼？', slug: 'rpc-centralization' },
          { label: '第 3 章　死信箱與 C2', slug: 'ch03-dead-drop' },
        ]},
        { label: '攻擊怎麼運作', items: [
          { label: '第 4 章　EtherHiding 原理', slug: 'ch04-etherhiding' },
          { label: '第 5 章　騙你動手的三種誘餌', slug: 'ch05-lures' },
          { label: '補充：ClearFake／ClickFix／CLEARSHORT 詳解', slug: 'clearfake-clickfix' },
        ]},
        { label: '真實世界', items: [
          { label: '第 6 章　真實案例', slug: 'ch06-cases' },
          { label: '第 7 章　手法演進 2023→2026', slug: 'ch07-evolution' },
        ]},
        { label: '防禦與練習', items: [
          { label: '第 8 章　怎麼防？', slug: 'ch08-defense' },
          { label: '第 9 章　安全動手體驗', slug: 'ch09-hands-on' },
          { label: '實戰：怎麼看 BscScan 合約頁', slug: 'bscscan-guide' },
          { label: '第 10 章　總複習', slug: 'ch10-review' },
        ]},
        { label: '進階附錄（資安人員）', collapsed: true, items: [
          { label: 'A. ATT&CK 對照', slug: 'appendix/attack-mapping' },
          { label: 'B. SOC 狩獵清單', slug: 'appendix/hunting' },
          { label: 'C. 精選 IoC（已 defang）', slug: 'appendix/iocs' },
          { label: 'D. 參考資料', slug: 'appendix/references' },
          { label: 'E. 延伸學習', slug: 'appendix/further' },
        ]},
        { label: '工具頁', items: [
          { label: '名詞表', slug: 'glossary' },
          { label: '關於本站', slug: 'about' },
        ]},
      ],
    }),
  ],
});
