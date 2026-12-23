window.MathJax = {
  tex: {inlineMath: [['\\(', '\\)']], displayMath: [['\\[', '\\]']], processEscapes: true},
  options: {skipHtmlTags: ['script','noscript','style','textarea','pre','code']},
  startup: {typeset: true}
};
(function () {
  // instant navigation swaps the DOM without reloading: re-typeset after every page change
  function hook() {
    var MJ = window.MathJax;
    if (!MJ || !MJ.startup || !MJ.startup.promise || typeof MJ.typesetPromise !== "function") { setTimeout(hook, 80); return; }
    MJ.startup.promise.then(function () {
      if (hook.done) return;
      if (!window.document$ || typeof window.document$.subscribe !== "function") { setTimeout(hook, 80); return; }
      hook.done = true;
      window.document$.subscribe(function () {
        try {
          if (MJ.startup.output && MJ.startup.output.clearCache) MJ.startup.output.clearCache();
          MJ.typesetClear();
          MJ.texReset();
          MJ.typesetPromise();
        } catch (e) {}
      });
    });
  }
  hook();
})();
