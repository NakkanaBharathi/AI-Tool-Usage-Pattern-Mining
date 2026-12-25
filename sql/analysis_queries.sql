
-- 1. Total number of respondents
SELECT COUNT(*) AS total_respondents
FROM ai_tool_usage;


-- 2. Most popular AI tool categories
SELECT
    "Which Ai tools do you use most often?" AS ai_tool,
    COUNT(*) AS total_users
FROM ai_tool_usage
GROUP BY 1
ORDER BY total_users DESC;


-- 3. Most common AI usage purposes
SELECT
    "What do you mainly used Ai tools for?" AS purpose,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1
ORDER BY respondents DESC;


-- 4. AI usage frequency
SELECT
    "How often do you use AI Tools?" AS usage_frequency,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1
ORDER BY respondents DESC;


-- 5. AI tool selection factors
SELECT
    "What matters most when choosing AI tool" AS selection_factor,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1
ORDER BY respondents DESC;


-- 6. AI tool vs usage frequency
SELECT
    "Which Ai tools do you use most often?" AS ai_tool,
    "How often do you use AI Tools?" AS usage_frequency,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1, 2
ORDER BY 1, respondents DESC;


-- 7. Biggest concerns about AI
SELECT
    "What is your biggest concern about AI and emerging technology" AS concern,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1
ORDER BY respondents DESC;


-- 8. Technology trends expected to have the biggest impact
SELECT
    "Which Technology trend do you think will have the biggest impact over the next 5 years" AS technology_trend,
    COUNT(*) AS respondents
FROM ai_tool_usage
GROUP BY 1
ORDER BY respondents DESC;
