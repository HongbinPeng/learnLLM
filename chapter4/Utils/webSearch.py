import os
import requests
import json
from dotenv import load_dotenv
# 加载 .env 文件中的环境变量
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '..','.env'))

def search(query: str) -> str:
    """
    一个基于百度千帆AI搜索API的实战网页搜索引擎工具。
    它会智能地解析搜索结果，优先返回直接答案或知识图谱信息。
    """
    print(f"🔍 正在执行 [百度千帆AI搜索] 网页搜索: {query}")
    try:
        api_key = os.getenv("BAIDU_QIANFAN_SEARCH_API_KEY")
        if not api_key:
            return "错误:BAIDU_QIANFAN_SEARCH_API_KEY 未在 .env 文件中配置。"
        
        # 百度千帆AI搜索API配置
        url = "https://qianfan.baidubce.com/v2/ai_search/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        # 请求体参数 - 直接使用字典，不进行手动json.dumps
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": query  # 使用传入的查询参数
                }
            ],
            "search_source": "baidu_search_v1",
            "resource_type_filter": [
                {
                    "type": "web",
                    "top_k": 4
                }
            ],
            "search_recency_filter": "week",
            "model": "ernie-3.5-8k",
            "temperature": "1e-10",
            "top_p": "1e-10",
            "search_mode": "auto",
            "enable_reasoning": True,
            "enable_deep_search": False,
            "max_completion_tokens": 2048,
            "response_format": "auto",
            "stream": False,
            "safety_level": "standard",
            "max_search_query_num": 10
        }
        # 发送POST请求 - 使用json参数直接传递字典，requests会自动处理序列化
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # 检查请求是否成功
        results = response.json()
        # print(results)
        # 智能解析:优先返回AI生成的直接答案
        if "choices" in results and results["choices"]:
            choice = results["choices"][0]
            if "message" in choice and "content" in choice["message"]:
                return choice["message"]["content"]
        
        # 如果没有AI生成的答案，返回原始搜索结果摘要
        if "references" in results and results["references"]:
            references = results["references"]
            snippets = [
                f"[{i+1}] {res.get('title', '')}\n{res.get('content', '')}\n链接: {res.get('url', '')}"
                for i, res in enumerate(references[:3])
            ]
            return "\n\n".join(snippets)
        
        return f"对不起，没有找到关于 '{query}' 的信息。"

        
    except requests.exceptions.RequestException as e:
        return f"搜索请求错误: {e}"
    except Exception as e:
        return f"搜索时发生错误: {e}"
'''
# 搜索结果响应测试示例：
{
    "choices": [
        {
            "finish_reason": "stop",
            "index": 0,
            "message": {
                "content": "### 今日热点新闻概览（2026年1月23日）\n\n#### **1. 联合国警告全球“水破产”时代已来临**\n- **核心内容**：联合国发布报告指出，全球水资源危机加剧，多国面临“水破产”风险，呼吁国际社会紧急应对^[1]^。\n- **背景补充**：报告强调气候变化、过度开发和污染是主要原因，部分地区已出现严重供水短缺。\n\n#### **2. 中国品牌价值与软实力跻身全球前列**\n- **核心内容**：国际机构评估显示，中国品牌国际影响力显著提升，软实力（如文化、科技）进入世界领先梯队^[1]^。\n- **数据支撑**：报告提及中国企业在高端制造、数字经济等领域的全球市场份额持续扩大。\n\n#### **3. 北半球极端寒潮引发气候争议**\n- **核心内容**：尽管全球变暖趋势持续，北半球多地遭遇历史性低温，专家分析称气候系统复杂性导致短期极端天气^[1]^。\n- **科学视角**：拉尼娜现象与北极涡旋异常被认为是最直接诱因。\n\n#### **4. 日本最大核电站机组重启或推迟**\n- **核心内容**：因安全审查未达标，日本关西电力公司可能延迟重启大阪附近核电站机组^[1]^。\n- **历史背景**：该核电站曾因福岛核事故后加强监管，重启计划屡遭波折。\n\n#### **5. 英国保守党内部分裂危机**\n- **核心内容**：保守党要员公开倒戈，党内右翼势力面临分裂或重组抉择^[1]^。\n- **政治影响**：分析认为这可能动摇英国首相的执政基础，加剧脱欧后政治动荡。\n\n#### **6. 美联储主席遭刑事调查**\n- **核心内容**：美国司法部对美联储主席展开调查，涉及货币政策决策透明度问题，加剧金融市场不确定性^[1]^。\n- **市场反应**：调查消息公布后，美元指数和美股期货短线下跌。\n\n#### **7. 特朗普再度滥用“国家紧急状态”**\n- **核心内容**：为获取石油收入，特朗普政府绕过国会，试图通过“国家紧急状态”授权开采委内瑞拉石油^[1]^。\n- **争议焦点**：批评者指出此举违反宪法分权原则，可能引发司法挑战。\n\n#### **8. 日本大阪地标通天阁附近火灾**\n- **核心内容**：大阪著名旅游景点通天阁周边发生火灾，未造成人员伤亡，但部分历史建筑受损^[1]^。\n- **现场情况**：火势已控制，起火原因正在调查中。",
                "role": "assistant"
            }
        }
    ],
    "is_safe": true,
    "references": [
        {
            "content": " 联合国报告警告全球“水破产”时代已来临 2026-01-21 国际机构:中国品牌价值与软实力跻身全球前列 2026-01-21 新闻分析丨既然全球变暖,北半球为何如此“大寒” 2026-01-21 欧洲“旅行式派兵”和“观望式反制”的背后 2026-01-20 日本最大核电站机组重启可能推迟 2026-01-19 观天下丨保守党要员倒戈 英国右翼面临分裂还是重组? 2026-01-19 热点问答...",
            "date": "2026-1-22",
            "icon": "https://ss1.baidu.com/6ONXsjip0QIZ8tyhnq/it/u=2505333049,1021624375&fm=195&app=88&f=JPEG?w=200&h=200",
            "id": 1,
            "image": null,
            "title": "新华网",
            "type": "web",
            "url": "https://www.xinhuanet.com/worldpro/fysj/index.html",
            "video": null,
            "web_anchor": "新华网",
            "website": ""
        }
    ],
    "request_id": "e1467de7-e397-4c76-ae36-d385749e6f19",
    "safe_classification": "正常",
    "usage": {
        "completion_tokens": 551,
        "prompt_tokens": 852,
        "prompt_tokens_details": {
            "cached_tokens": 384
        },
        "total_tokens": 1403
    }
}
'''
if __name__ == '__main__':
    print(search("今天星期几？有什么新闻？"))

