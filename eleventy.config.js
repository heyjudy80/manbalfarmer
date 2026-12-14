module.exports = function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy({ "src/assets/img": "assets/img" });
  eleventyConfig.addPassthroughCopy({ "src/assets/js": "assets/js" });
  eleventyConfig.addPassthroughCopy({ "src/assets/uploads": "assets/uploads" });
  eleventyConfig.addPassthroughCopy({ "src/admin/config.yml": "admin/config.yml" });

  // 스마트스토어 링크에 유입 추적용 NT 파라미터를 붙입니다 (비즈어드바이저 > 마케팅분석에서 확인).
  eleventyConfig.addFilter("track", (url, detail) => {
    if (!url || !url.includes("smartstore.naver.com")) return url;
    const sep = url.includes("?") ? "&" : "?";
    return `${url}${sep}nt_source=homepage&nt_medium=website&nt_detail=${encodeURIComponent(detail || "main")}`;
  });

  const toDate = (d) => (d instanceof Date ? d : new Date(d));
  eleventyConfig.addFilter("dateKo", (d) => {
    const x = toDate(d);
    return `${x.getFullYear()}.${String(x.getMonth() + 1).padStart(2, "0")}.${String(x.getDate()).padStart(2, "0")}`;
  });
  eleventyConfig.addFilter("isoDate", (d) => toDate(d).toISOString().slice(0, 10));
  eleventyConfig.addFilter("json", (v) => JSON.stringify(v));
  eleventyConfig.addFilter("limit", (arr, n) => (arr || []).slice(0, n));
  eleventyConfig.addFilter("findHerb", (items, id) => items.find((h) => h.id === id) || items[0]);
  eleventyConfig.addFilter("countCat", (items, cat) => items.filter((h) => h.categories.includes(cat)).length);

  eleventyConfig.addCollection("news", (api) =>
    api.getFilteredByGlob("src/news/posts/*.md").sort((a, b) => b.date - a.date)
  );

  // 소식 목록: 분류별로 12개씩 나눈 페이지 목록 (/news/, /news/page/2/, /news/tips/, /news/tips/page/2/ …)
  const NEWS_CATEGORIES = [
    { name: "전체", slug: "" },
    { name: "수확·출고 소식", slug: "harvest" },
    { name: "허브 활용팁", slug: "tips" },
    { name: "농장 이야기", slug: "story" },
    { name: "허브버킷 체험", slug: "herbbucket" }
  ];
  const PER_PAGE = 12;
  const catUrl = (slug, n) => `/news/${slug ? slug + "/" : ""}${n > 1 ? `page/${n}/` : ""}`;
  eleventyConfig.addGlobalData("newsCategories", NEWS_CATEGORIES.map((c) => ({ ...c, url: catUrl(c.slug, 1) })));
  eleventyConfig.addCollection("newsPages", (api) => {
    const all = api.getFilteredByGlob("src/news/posts/*.md").sort((a, b) => b.date - a.date);
    const pages = [];
    for (const c of NEWS_CATEGORIES) {
      const posts = c.slug ? all.filter((p) => p.data.category === c.name) : all;
      const total = Math.max(1, Math.ceil(posts.length / PER_PAGE));
      for (let n = 1; n <= total; n++) {
        pages.push({
          name: c.name, slug: c.slug, page: n, total, count: posts.length,
          url: catUrl(c.slug, n),
          prev: n > 1 ? catUrl(c.slug, n - 1) : null,
          next: n < total ? catUrl(c.slug, n + 1) : null,
          items: posts.slice((n - 1) * PER_PAGE, n * PER_PAGE)
        });
      }
    }
    return pages;
  });

  return {
    dir: { input: "src", includes: "_includes", data: "_data", output: "_site" },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk"
  };
};
