// Medium finder quiz + original-or-print checklist.
(function () {
  var qz = document.querySelector('[data-quiz]');
  if (qz) {
    var QD = JSON.parse(qz.querySelector('.quiz-data').textContent), qo = qz.querySelector('[data-out]'), rs = qz.querySelector('[data-reset]');
    var qe = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    qz.querySelector('[data-go]').addEventListener('click', function () {
      var tally = {}, order = [];
      qz.querySelectorAll('input[type=radio]:checked').forEach(function (r) {
        if (!(r.value in tally)) { tally[r.value] = 0; order.push(r.value); }
        tally[r.value]++;
      });
      if (!order.length) { var f = qz.querySelector('.chk-q'); if (f) f.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
      var best = order.reduce(function (a, b) { return tally[b] > tally[a] ? b : a; });
      var r = QD.res[best];
      qo.hidden = false;
      qo.innerHTML = '<div class="qres">' + (r.img ? '<img src="/assets/img/' + r.img + '.webp" alt="" width="120" height="120">' : '') +
        '<div><div>' + qe(QD.result) + '</div><div class="lvl">' + qe(r.h) + '</div><p>' + qe(r.p) + '</p>' +
        '<a class="btn btn-primary" href="' + r.u + '">' + qe(QD.read) + ' →</a></div></div>';
      if (rs) rs.hidden = false;
      qo.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    if (rs) rs.addEventListener('click', function () {
      qz.querySelectorAll('input[type=radio]').forEach(function (r) { r.checked = false; });
      qo.hidden = true; rs.hidden = true; qz.scrollIntoView({ behavior: 'smooth' });
    });
  }

  var ck = document.querySelector('[data-check]');
  if (ck) {
    // yes = +weight, no = -weight/2, not sure = 0; the highest level whose min score is reached wins
    var C = JSON.parse(ck.querySelector('.chk-data').textContent), co = ck.querySelector('[data-out]');
    var ce = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    ck.querySelector('[data-go]').addEventListener('click', function () {
      var score = 0, n = 0;
      ck.querySelectorAll('.chk-q').forEach(function (q) {
        var r = q.querySelector('input:checked');
        if (!r) return;
        n++;
        var w = parseFloat(q.getAttribute('data-w')), v = parseFloat(r.value);
        score += v > 0 ? w : v < 0 ? -w / 2 : 0;
      });
      co.hidden = false;
      if (n < 4) { co.className = 'result'; co.innerHTML = '<p>' + ce(C.min) + '</p>'; return; }
      var lv = C.levels[0], idx = 0;
      C.levels.forEach(function (l, i) { if (score >= l[0]) { lv = l; idx = i; } });
      var pct = Math.max(4, Math.min(100, Math.round((score + C.max) / (2 * C.max) * 100)));
      co.className = 'result ' + ['high', 'mid', 'low'][idx];
      co.innerHTML = '<div>' + ce(C.result) + '</div><div class="lvl">' + ce(lv[1]) + '</div>' +
        '<div class="meter"><i style="width:' + pct + '%"></i></div><p>' + ce(lv[2]) + '</p>';
      co.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  }
})();
