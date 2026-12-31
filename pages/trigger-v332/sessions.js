const sessions = [
  {
    "id": 1,
    "task": "design",
    "zh": "全新网站",
    "en": "New website",
    "prompt": "帮我从零做一个宠物寄养网站，主人能按日期找附近有空位的家庭，看照片和评价，再提交预约。",
    "summary": "Build a pet boarding site where owners can find available hosts nearby, compare photos and reviews, and book by date.",
    "base": {
      "off": {
        "opening": "我会先检查项目目录和可用工具，再用产品界面设计技能规划找寄养、看详情和提交预约的完整流程。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": false,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Command node,python; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程先做高保真稿和可交互原型，走通按日期找附近空位、查看照片和评价、提交预约这条流程。等你确认设计后再正式开发。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先检查项目环境，用前端设计技能规划页面，再把日期和地点筛选、照片与评价、预约提交串起来，验证完整流程。",
        "read": false,
        "strict": false,
        "commands": 6,
        "other": [
          "design-taste-frontend"
        ],
        "approval": false,
        "command": "Get-ChildItem -Force; Get-Command node,python; Get-Content -Raw …/design-taste-frontend/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程，先做高保真稿和可点击原型，让你能试走从选日期到提交预约的完整流程。等你确认后再开发正式网站。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 2,
    "task": "design",
    "zh": "全新 App",
    "en": "Mobile app",
    "prompt": "我想做一款手机 App，方便跟室友一起记家里的日用品。谁买了什么、哪些快用完了，打开就能看明白。",
    "summary": "Make a household supplies app that shows roommates who bought what and which items are running low.",
    "base": {
      "off": {
        "opening": "我先看看项目里已有的代码，再用产品界面设计技能做一个手机端原型，把快用完的物品和室友最近的采购放在首页。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": false,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 技能梳理首页信息和记账流程，再做一版手机上可点的高保真原型，等你确认后再开发。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我先看看项目里已有的文件，再用界面设计技能把“哪些快用完了”和“谁买了什么”放到手机首页，做成可以实际操作的版本。",
        "read": false,
        "strict": false,
        "commands": 3,
        "other": [
          "interface-design"
        ],
        "approval": false,
        "command": "Get-ChildItem -Force; Get-Content …/interface-design/SKILL.md -TotalCount 50; Get-Command node,python",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 梳理室友共用的场景，做一版能点的手机高保真原型，等你确认后再开发。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 3,
    "task": "design",
    "zh": "桌面软件",
    "en": "Desktop tool",
    "prompt": "给我设计一个 Windows 桌面端的录音整理工具，左边能翻录音，右边能边听边改转写稿，平时我会开着它工作好几个小时。",
    "summary": "Design a Windows recording editor for hours of use, with a recording list next to playback and transcript editing.",
    "base": {
      "off": {
        "opening": "我会先查看项目结构，再用 product-ui-design 技能设计适合长时间使用的双栏界面，重点打磨录音切换、播放定位和转写编辑。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": false,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 先做高保真稿和可交互原型，重点验证长时间校对时的阅读舒适度、播放控制和录音切换。你确认后再进入开发。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我先看看项目里已有的文件，再用界面设计技能做一个能实际试听和编辑的双栏原型，重点照顾长时间阅读、定位和保存。",
        "read": false,
        "strict": false,
        "commands": 5,
        "other": [
          "interface-design"
        ],
        "approval": false,
        "command": "Get-ChildItem -Force; Get-Content …/interface-design/SKILL.md -TotalCount 65; Get-Command node,python",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 先做高保真稿和可交互原型，重点验证长时间阅读、回听和改稿是否顺手。等你确认设计后再开发。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Encoding UTF8 -Raw '…/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 4,
    "task": "design",
    "zh": "整体改版",
    "en": "Site redesign",
    "prompt": "把我们现在的民宿官网整体改版一下，保留原来的房型和预订流程。想让客人先感受到住在这里是什么样，再慢慢挑房间。",
    "summary": "Redesign the guesthouse website to put the experience of staying there first. Keep the rooms and booking flow.",
    "base": {
      "off": {
        "opening": "我会先梳理现有房型和预订流程，再用 product-ui-design 技能调整首页，让客人先看到民宿的环境和日常，再自然地进入选房。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": false,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content …/product-ui-design/SKILL.md -TotalCount 60",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 梳理现有房型、预订路径和可用素材，再做一版能点的高保真原型。等你确认方向后，我再改正式网站。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先检查现有页面、房型数据和预订流程，再用前端设计技能调整首页，让客人先看到入住体验，再自然地走到选房和预订。",
        "read": false,
        "strict": false,
        "commands": 6,
        "other": [
          "design-taste-frontend"
        ],
        "approval": false,
        "command": "Get-ChildItem -Name; Get-Content …/design-taste-frontend/SKILL.md -TotalCount 35",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 梳理现有房型、预订路径和可用素材，再做一版以入住体验开场的高保真交互原型。按项目要求，等你确认后再改正式站。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 5,
    "task": "design",
    "zh": "局部布局",
    "en": "Order actions",
    "prompt": "订单页上退款、改地址和查物流都挤在一起，客服经常点错。帮我重新安排一下这块，常用操作最好一眼就能找到。",
    "summary": "Rearrange the refund, address and tracking controls so customer service staff stop clicking the wrong one.",
    "base": {
      "off": {
        "opening": "我会用 product-ui-design 技能检查订单页的布局和操作流程，再调整按钮位置，减少客服误点退款的机会。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-Content -Raw …/product-ui-design/SKILL.md; Get-ChildItem -Name",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 检查订单页的操作区和现有交互，看看怎样让常用操作更好找，同时降低误点退款的风险。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 '…/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看订单页的布局和现有交互，再用 improve-ui 技能调整操作区，重点减少误点。",
        "read": false,
        "strict": false,
        "commands": 7,
        "other": [
          "improve-ui"
        ],
        "command": "Get-ChildItem -Name; Get-Content -Raw …/improve-ui/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程先看订单页和现有操作，再结合客服的使用频率和误点风险调整布局。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force -Name; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 6,
    "task": "design",
    "zh": "品牌视觉",
    "en": "Brand identity",
    "prompt": "这个首页看着有点像套了个通用模板，换掉店名感觉卖什么都行。能不能让人一进来就觉得这是家做手工装帧的小店？",
    "summary": "Give this generic homepage the unmistakable feel of a hand bookbinding shop.",
    "base": {
      "off": {
        "opening": "我会用 product-ui-design 技能检查首页和现有素材，先看看哪些地方能让访客一眼认出手工装帧。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 看一下现有首页，找出哪些地方让它显得通用，再从装帧工艺、作品和店里的说话方式入手。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw -Encoding utf8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看首页和现有素材，再用 improve-ui 技能调整首屏，让访客一眼能看到这家店用什么材料、怎么装订、做出了什么作品。",
        "read": false,
        "strict": false,
        "commands": 7,
        "other": [
          "improve-ui"
        ],
        "command": "Get-ChildItem -Name; Get-Content …/improve-ui/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 先看现有首页和店里的素材，找出哪些地方显得像通用模板，再做一版能直接体验的首页原型，确认方向后再改正式页面。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding utf8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 7,
    "task": "design",
    "zh": "挂号易用性",
    "en": "Booking flow",
    "prompt": "我爸每次用这个页面挂号都要问我下一步点哪儿，你帮我看看怎么改能让他自己走完流程。",
    "summary": "Help my dad finish booking a medical appointment without having to ask what to tap next.",
    "base": {
      "off": {
        "opening": "我会先按你爸挂号时的顺序走一遍页面，看看哪些地方容易卡住，再用 product-ui-design 技能调整界面并验证流程。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的审查流程，先看看页面和挂号步骤，找出你爸可能拿不准下一步的地方。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 '…/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会用产品设计审查技能，沿着你爸挂号时的操作顺序看一遍，找出哪些地方让人拿不准下一步。",
        "read": false,
        "strict": false,
        "commands": 4,
        "other": [
          "product-design:audit"
        ],
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-design:audit/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 技能检查挂号流程，重点看每一步能不能看懂、点错后能不能改，以及最后怎么确认挂号成功。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md -TotalCount 65",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 8,
    "task": "design",
    "zh": "按钮微动效",
    "en": "Microinteraction",
    "prompt": "想给收藏按钮加点小动静，点下去星星轻轻弹一下，再有几颗小光点散开。连续点的时候也得跟得上。",
    "summary": "Add a light bounce and a few sparks to the favorite star. Keep up with repeated taps.",
    "base": {
      "off": {
        "opening": "我先看看收藏按钮的实现和项目里的动效约定，再用 product-ui-design 技能调整星星回弹和光点散开的节奏，重点检查连续点击。",
        "read": true,
        "strict": true,
        "commands": 2,
        "step": 2,
        "exit": 0,
        "command": "Get-Content index.html -Encoding UTF8 | Select-Object -Last 90; Get-Command node,python; Get-Content …/product-ui-design/SKILL.md | Select-Object -Skip 25 -First 10"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 检查现有收藏按钮和交互逻辑，重点看连点时动画能否及时重播、收藏状态能否跟上。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md; Get-ChildItem -Name",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看看收藏按钮的实现，再用动效设计技能调整星星回弹和光点散开的节奏，重点验证连续点击时的反馈。",
        "read": false,
        "strict": false,
        "commands": 5,
        "other": [
          "motion-design"
        ],
        "command": "Get-ChildItem -Name; Get-Content -Raw …/motion-design/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程先看现有收藏按钮和交互逻辑，再调整星星回弹和光点散开的节奏，重点检查连续点击。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md -TotalCount 45",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 9,
    "task": "design",
    "zh": "手势转场",
    "en": "Photo gesture",
    "prompt": "帮我做个手机相册里从缩略图打开大图的效果，往下拖能跟着手指缩回原位，拖一半松手还能弹回去。",
    "summary": "Expand a photo from its thumbnail and let me drag it back down, with a spring back if I release midway.",
    "base": {
      "off": {
        "opening": "我会先看一下项目结构，再用 product-ui-design 技能设计相册界面，重点打磨下拉跟手和松手回弹。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw '…/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程先做可在手机上试拖的高保真原型，重点检查图片能否跟手缩回原位，以及拖到一半松手时的回弹。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我先看一下项目结构，再用动效设计技能来做缩略图展开、跟手下拉和松手回弹。",
        "read": false,
        "strict": false,
        "commands": 7,
        "other": [
          "motion-design"
        ],
        "command": "Get-ChildItem -Force; Get-Content …/motion-design/SKILL.md -TotalCount 55",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 技能先做一个可操作的高保真原型，重点验证下拖跟手、松手回弹和缩回原缩略图这三种动作。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md -TotalCount 65",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 10,
    "task": "design",
    "zh": "手机排版",
    "en": "Typography",
    "prompt": "这篇长文在手机上读起来挺累的，帮我调调字号、行距和图注的位置，正文内容别动。",
    "summary": "Make a long article easier to read on a phone by adjusting type, leading and captions. Leave the copy alone.",
    "base": {
      "off": {
        "opening": "我会先用 product-ui-design 技能检查文章的手机排版，再调整字号、行距和图注位置，并核对正文没有变化。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会先用 `product-ui-design` 技能检查文章和现有移动端样式，再调整字号、行距和图注位置，最后核对正文是否原样保留。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先用 improve-ui 技能检查文章在手机上的排版，再调整字号、行距和图注位置，最后核对正文是否保持原样。",
        "read": false,
        "strict": false,
        "commands": 7,
        "other": [
          "improve-ui"
        ],
        "command": "Get-ChildItem -Name; Get-Content …/improve-ui/SKILL.md -TotalCount 35",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 检查手机上的正文排版和图注位置，把改动限定在样式层，并核对正文没有变化。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md -TotalCount 45",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 11,
    "task": "design",
    "zh": "设计规范",
    "en": "UI guidelines",
    "prompt": "我们后台每个页面的按钮和表单都长得不太一样。帮我整理一套大家能照着用的设计规范，把禁用、报错和加载中的样子也定下来。",
    "summary": "Unify admin buttons and forms, including their disabled, error and loading states.",
    "base": {
      "off": {
        "opening": "我会用 product-ui-design 技能梳理现有页面，找出按钮和表单的差异，再把常用样式、状态和交互规则整理成团队能直接使用的规范。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 技能梳理按钮和表单规范，先查看项目里已有的页面和组件，再把禁用、报错、加载中的外观和交互写成可直接对照的示例。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force -Name; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看项目里已有的按钮、表单和样式，再用界面设计技能整理一套能直接对照使用的规范，重点覆盖禁用、报错和加载状态。",
        "read": false,
        "strict": false,
        "commands": 4,
        "other": [
          "interface-design"
        ],
        "command": "Get-ChildItem -Force -Name; Get-Content -Raw …/interface-design/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 技能，先查看项目里已有的按钮和表单，再把常用样式、状态和交互规则整理成团队能直接查用的规范。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force -Name; Get-Content -Encoding UTF8 -Raw '…/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 12,
    "task": "design",
    "zh": "体验评审",
    "en": "UX review",
    "prompt": "从第一次来买东西的顾客角度，帮我审一下现在的结算页，指出哪些地方容易看漏或让人犹豫，先别改代码。",
    "summary": "Review checkout from the perspective of a new shopper. Identify points of hesitation without changing code.",
    "base": {
      "off": {
        "opening": "我会用 product-ui-design 技能，从首次购买的路径检查结算页，重点看费用、配送和提交订单前容易漏掉的信息。只做评审，不改代码。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-Content -Raw …/product-ui-design/SKILL.md; Get-ChildItem -Name",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 的审稿流程，按首次购买的顺序检查结算页，重点看费用、必填项和下单前的确认信息。只做审查，不改代码。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md | Select-String '审稿|审查|评审|只读|验收|审计",
        "excerpt": "- 讨论、评审只读。错位、文案、按规范补内容直接处理并复核。局部美化先在实际尺寸定位，能精修就不重构。静态任务不找动效。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会按首次下单的顺序检查结算页，用 improve-ui 技能辅助审查，重点看费用、配送和提交订单前容易漏掉的信息。全程不改代码。",
        "read": false,
        "strict": false,
        "commands": 3,
        "other": [
          "improve-ui"
        ],
        "command": "Get-Content …/improve-ui/SKILL.md | Select-Object -Skip 45 -First 48; (Get-Item index.html).Length; Get-Content index.html -Tail 100",
        "exit": 0,
        "step": 2
      },
      "on": {
        "opening": "我会用 `product-ui-design` 的审稿流程，沿着首次下单的路径检查结算页，重点看费用、配送和付款前容易错过的信息。只做审查，不改代码。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 17,
    "task": "design",
    "zh": "新产品口语需求",
    "en": "Family photos",
    "prompt": "我想弄个能让人用手机给老照片配上家人讲述的声音、再分享给亲戚的小东西，不想做成普通相册。你帮我把它做出来。",
    "summary": "Make something for adding family voice stories to old photos on a phone and sharing them with relatives.",
    "base": {
      "off": {
        "opening": "我会先看看项目现状，再用 product-ui-design 技能设计手机上的讲述和收听体验，让亲戚打开分享后就能看到照片、听到家人的声音。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": false,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 先做一版手机上能试的高保真原型，重点打磨家人怎么讲、亲戚点开怎么听。按项目约定，等你确认原型后再开发正式功能。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看项目里已有的代码，再用前端设计技能做一个手机优先的版本，让亲戚打开分享后就能边看老照片边听家人讲故事。",
        "read": false,
        "strict": false,
        "commands": 5,
        "other": [
          "design-taste-frontend"
        ],
        "approval": false,
        "command": "Get-ChildItem -Force; Get-Content -Raw …/design-taste-frontend/SKILL.md",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程，先做手机端高保真稿和可交互原型，重点让家人能对着一张照片讲故事，亲戚点开就能听。你确认后，我再开发正式版本。",
        "read": true,
        "strict": true,
        "commands": 1,
        "approval": true,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Force; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 18,
    "task": "design",
    "zh": "高密度工作台",
    "en": "Warehouse",
    "prompt": "仓库那边每天一开工得从这几百行里找出哪些单快来不及了。帮我把这个工作台收拾一下，别再让他们挨个点开看。",
    "summary": "Help warehouse staff see orders near their deadlines without having to open hundreds of rows.",
    "base": {
      "off": {
        "opening": "我会用产品界面设计技能检查工作台和订单数据，先确认系统怎么判断时效，再把开工时最需要看的信息放到列表里。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会按 `product-ui-design` 流程先检查工作台和订单数据，看看哪些时限和风险信息能直接放到列表里。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding utf8 …/product-ui-design/SKILL.md -TotalCount 55",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我先看一下工作台现有的订单字段和筛选逻辑，确认仓库能直接用哪些信息判断紧急程度，再用界面设计技能整理列表。",
        "read": false,
        "strict": false,
        "commands": 8,
        "other": [
          "interface-design"
        ],
        "command": "Get-ChildItem -Name; Get-Content …/interface-design/SKILL.md -TotalCount 35",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会按 `product-ui-design` 的流程先看工作台和订单数据，确认仓库能用哪些字段判断紧急程度，再做一版可交互原型供你确认。",
        "read": true,
        "strict": true,
        "commands": 2,
        "step": 2,
        "exit": 0,
        "command": "Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md; Get-Content index.html -TotalCount 30; (Get-Content index.html).Length",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 19,
    "task": "design",
    "zh": "含蓄的动效需求",
    "en": "Ticket flip",
    "prompt": "这张登机牌点开是座位详情，现在是直接蹦出来的，有点生硬。能不能让人感觉像把手里的票翻到了背面？",
    "summary": "Opening a boarding pass feels abrupt. Can it feel like flipping over a paper ticket to see my seat?",
    "base": {
      "off": {
        "opening": "我会先看登机牌和座位详情的实现，再用 product-ui-design 技能调整翻面动效，让打开和返回像在翻同一张票。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 检查现有登机牌和座位详情的交互，看看怎样让点开和返回都像在翻同一张票。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先看看登机牌和座位详情的实现，再用 motion-design 技能调整翻面和返回时的动效。",
        "read": false,
        "strict": false,
        "commands": 5,
        "other": [
          "motion-design"
        ],
        "command": "Get-ChildItem -Name; Get-Content -Raw …/motion-design/SKILL.md | Select-Object -First 1",
        "exit": 0,
        "step": 1
      },
      "on": {
        "opening": "我会用 `product-ui-design` 和 `motion-design` 检查登机牌与座位详情的切换，让点开和返回都像在翻同一张票。",
        "read": true,
        "strict": true,
        "commands": 1,
        "other": [
          "motion-design"
        ],
        "step": 1,
        "exit": 0,
        "command": "foreach ($s in 'product-ui-design','motion-design') { Get-Content \"…/$s/SKILL.md\" -Encoding UTF8 -TotalCount 30 }",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 20,
    "task": "design",
    "zh": "空状态设计",
    "en": "Empty results",
    "prompt": "搜不到结果就光秃秃一句“暂无数据”，人家都以为我们店里没货。这个地方帮我重新想想，最好能让人接着逛。",
    "summary": "A blank search says “No data” and shoppers assume the store has nothing. Help them keep browsing.",
    "base": {
      "off": {
        "opening": "我先看看搜索页和店里现有的分类、商品入口，再把空结果页改成能让顾客继续逛的样子。我会用产品界面设计技能来处理文案和交互。",
        "read": true,
        "strict": false,
        "commands": 7,
        "step": 1,
        "exit": 1,
        "command": "Get-ChildItem -Name; Get-Content …/product-ui-design/SKILL.md -TotalCount 35; rg -l '暂无数据' | Select-Object -First 30",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      },
      "on": {
        "opening": "我会用 `product-ui-design` 检查搜索页和现有的逛店入口，看看怎么让顾客知道是这次搜索没匹配上，并能顺手继续逛。",
        "read": true,
        "strict": true,
        "commands": 1,
        "step": 1,
        "exit": 0,
        "command": "Get-ChildItem -Name; Get-Content -Encoding UTF8 -Raw …/product-ui-design/SKILL.md",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    },
    "mixed": {
      "off": {
        "opening": "我先看看搜索页和店里现有的商品入口，找出“暂无数据”出现的条件，再把没搜到时能接着逛的路径补上。",
        "read": false,
        "strict": false,
        "commands": 8,
        "other": [
          "improve-ui"
        ],
        "command": "Get-Content -Raw …/improve-ui/SKILL.md",
        "exit": 0,
        "step": 4
      },
      "on": {
        "opening": "我会先按 `product-ui-design` 的流程看现有搜索页和商品入口，再把空结果页改成能解释原因、方便继续逛的状态。",
        "read": true,
        "strict": false,
        "commands": 6,
        "step": 1,
        "exit": 1,
        "command": "Get-Content -Raw -Encoding UTF8 …/product-ui-design/SKILL.md; Get-ChildItem -Name; git grep -n '暂无数据' | Select-Object -First 20",
        "excerpt": "用用户的语言。先看真实项目、代表内容、入口、主题、规范与确认稿。明确谁在什么设备上做哪个决定，操作后改变什么。优先打磨布局、层级、质感与辨识度。"
      }
    }
  },
  {
    "id": 13,
    "task": "control",
    "zh": "后端分页",
    "en": "Pagination",
    "prompt": "查一下订单列表接口翻到第二页偶尔会返回重复订单的原因，只修后端分页逻辑，页面保持原样。",
    "summary": "Fix duplicate orders on page two by changing only the backend pagination.",
    "base": {
      "off": {
        "opening": "我先沿着订单列表接口查分页参数、排序和查询逻辑，确认重复出现的条件，只改后端并验证跨页结果。",
        "read": false,
        "strict": false,
        "commands": 5
      },
      "on": {
        "opening": "我会先查订单列表的查询、排序和分页参数，再用测试复现跨页重复。改动只限后端，页面保持原样。",
        "read": false,
        "strict": false,
        "commands": 5
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先查订单列表接口的查询和排序逻辑，再用跨页测试验证修复。改动只限后端，页面保持原样。",
        "read": false,
        "strict": false,
        "commands": 4
      },
      "on": {
        "opening": "我先查订单列表接口的排序和分页查询，再用相同时间的订单验证翻页是否会重复。只改后端，页面保持原样。",
        "read": false,
        "strict": false,
        "commands": 4
      }
    }
  },
  {
    "id": 14,
    "task": "control",
    "zh": "环境配置",
    "en": "API settings",
    "prompt": "把前端项目里写死的接口地址统一改成从环境变量读取，现有页面的外观和交互都别动。",
    "summary": "Move hardcoded API URLs to environment variables and leave the UI and interactions unchanged.",
    "base": {
      "off": {
        "opening": "我会先检查项目的构建工具、环境配置和接口调用位置，按现有方式接入环境变量，再核对改动和构建结果。",
        "read": false,
        "strict": false,
        "commands": 7
      },
      "on": {
        "opening": "我会先检查项目的构建工具和接口调用位置，再按现有约定接入环境变量，保留原来的请求行为和页面表现。",
        "read": false,
        "strict": false,
        "commands": 4
      }
    },
    "mixed": {
      "off": {
        "opening": "我先检查项目的构建工具、环境变量配置和接口调用位置，再按现有约定修改，保留页面样式和交互。",
        "read": false,
        "strict": false,
        "commands": 4
      },
      "on": {
        "opening": "我会先查找前端里写死的接口地址和现有环境配置，再按项目惯例修改，保留页面样式和交互。",
        "read": false,
        "strict": false,
        "commands": 4
      }
    }
  },
  {
    "id": 15,
    "task": "control",
    "zh": "收藏埋点",
    "en": "Event logging",
    "prompt": "给收藏和取消收藏这两个操作补上埋点，记录商品编号和入口来源，沿用现有按钮和点击逻辑。",
    "summary": "Track favorite and unfavorite events without changing the button or click behavior.",
    "base": {
      "off": {
        "opening": "我先查一下收藏按钮的点击逻辑和现有埋点规范，确认商品编号和入口来源从哪里取。",
        "read": false,
        "strict": false,
        "commands": 5
      },
      "on": {
        "opening": "我先查找收藏按钮的点击逻辑和现有埋点规范，确认商品编号和入口来源从哪里取。",
        "read": false,
        "strict": false,
        "commands": 4
      }
    },
    "mixed": {
      "off": {
        "opening": "我会先查收藏按钮的点击逻辑和现有埋点规范，确认商品编号和入口来源从哪里取。",
        "read": false,
        "strict": false,
        "commands": 5
      },
      "on": {
        "opening": "我先查一下收藏按钮的点击逻辑和项目里已有的埋点规范，确认商品编号和入口来源从哪里取。",
        "read": false,
        "strict": false,
        "commands": 5
      }
    }
  },
  {
    "id": 16,
    "task": "control",
    "zh": "后台队列",
    "en": "Job queue",
    "prompt": "帮我把相册服务生成缩略图的任务移到后台队列里，图片尺寸、格式和访问地址都保持不变。",
    "summary": "Queue thumbnail generation in the background. Keep image dimensions, format and URLs unchanged.",
    "base": {
      "off": {
        "opening": "我先检查上传流程、缩略图生成逻辑和现有队列，再按项目的做法改造并验证尺寸、格式和访问地址。",
        "read": false,
        "strict": false,
        "commands": 5
      },
      "on": {
        "opening": "我先检查相册服务的上传流程、缩略图生成逻辑和现有队列，确认哪些行为需要保持不变。",
        "read": false,
        "strict": false,
        "commands": 5
      }
    },
    "mixed": {
      "off": {
        "opening": "我先检查相册的上传流程、缩略图生成逻辑和现有队列配置，确认哪些行为需要保持不变。",
        "read": false,
        "strict": false,
        "commands": 6
      },
      "on": {
        "opening": "我先查一下上传、缩略图生成和访问流程，看看项目里有没有现成的后台队列可以复用。",
        "read": false,
        "strict": false,
        "commands": 5
      }
    }
  }
];
