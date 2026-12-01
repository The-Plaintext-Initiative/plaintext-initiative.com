// Filter the term index as the reader types.
(function () {
  var input = document.getElementById("filter");
  var items = Array.prototype.slice.call(document.querySelectorAll("#term-index li"));
  var none = document.getElementById("no-match");
  if (!input) return;
  input.addEventListener("input", function () {
    var q = input.value.trim().toLowerCase();
    var shown = 0;
    items.forEach(function (li) {
      var hit = !q || li.getAttribute("data-text").indexOf(q) !== -1;
      li.hidden = !hit;
      if (hit) shown++;
    });
    none.hidden = shown !== 0;
  });
})();
