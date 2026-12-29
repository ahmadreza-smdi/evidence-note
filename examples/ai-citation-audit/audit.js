"use strict";
const node = id => document.getElementById(id);
const {words, data, web, source} = JSON.parse(node("study").textContent);
const sizes = ["small", "medium", "large"], counts = ["10–49", "50–249", "250+"];
const metrics = ["share", "points", "relative"];
const names = node("geo"), time = node("time"), lang = node("lang");
let selected = 1, guess = -1;
function current() {
  return data.find(r => r.geo === names.value && r.end === Number(time.value));
}
function place(code) {
  try {
    return new Intl.DisplayNames([lang.value], {type:"region"}).of(code === "EL" ? "GR" : code);
  } catch { return code; }
}
function warning(row) {
  return row.sensitive_to_rounding.split(" ").includes(metrics[selected]);
}
function result(row, w) {
  const values = ["end_pct", "gain_pp", "relative_pct"];
  const leader = row[metrics[selected]];
  const number = row[leader + "_" + values[selected]];
  return w.labels[sizes.indexOf(leader)] + " · " + number + (selected === 1 ? " " + w.gain : "%");
}
function makeNote() {
  const row = current(), w = words[lang.value];
  const claim = [place(row.geo), row.start+"–"+row.end, w.questions[selected], w.labels[guess]].join(" · ");
  const lines = sizes.map((key,i) => w.labels[i]+" ("+counts[i]+") "+row.start+" = "+
    row[key+"_start_pct"]+"%, "+row.end+" = "+row[key+"_end_pct"]+"%");
  return {
    schema:"ahmadreza-samadi/evidence-note", version:1, fictional:false,
    decision:w.task, claim, reference:"isoc_e_aits · A · C10-T951_X_L · ANY · PC_ENT · "+row.geo+" · 10-49, 50-249, GE250",
    scope:[w.unit, w.limit].join(". "), measure:w.questions[selected]+". "+w.formulas[selected],
    sourceTitle:"Eurostat · isoc_e_aits · "+row.start+"–"+row.end, sourceUrl:source,
    publisher:"Eurostat", observed:"", published:"2026-12-15", accessed:"2026-12-29",
    relation:sizes[guess]===row[metrics[selected]]?"supports":"contradicts",
    excerpt:lines.join("\n")+"\n"+w.win+" · "+result(row,w),
    limits:(warning(row)?w.weak+" ":"")+w.method+" "+w.use+" "+w.credit,
    nextCheck:w.next
  };
}
function render() {
  const w = words[lang.value], row = current();
  document.documentElement.lang = lang.value;
  document.documentElement.dir = lang.value === "en" ? "ltr" : "rtl";
  document.title = w.title+" | Ahmadreza Samadi";
  document.querySelectorAll("[data-copy]").forEach(n => n.textContent = w[n.dataset.copy]);
  node("site").href = web[lang.value];
  node("caption").textContent = place(row.geo)+" · "+row.start+"–"+row.end;
  node("formula").textContent = w.formulas[selected];
  node("start").textContent = row.start+" %";
  node("end").textContent = row.end+" %";
  node("gain").textContent = w.gain;
  node("relative").textContent = w.relative+" %";
  for (let i=0;i<3;i++) {
    const pick = node("metric"+i), size = node("choice"+i);
    pick.textContent = w.questions[i];
    pick.setAttribute("aria-pressed", String(selected===i));
    size.setAttribute("aria-pressed",String(guess===i));
    node("label"+i).textContent=w.labels[i];
  }
  const body=node("cells");
  body.replaceChildren();
  for (const [i,k] of sizes.entries()) {
    const tr=document.createElement("tr"), name=document.createElement("th");
    name.scope="row"; name.textContent=w.labels[i];tr.append(name);
    ["start_pct","end_pct","gain_pp","relative_pct"].forEach((key,j)=>{
      const td=document.createElement("td");
      td.textContent=row[k+"_"+key];
      td.dir="ltr";
      if (j === selected+1) td.classList.add("column");
      if (guess !== -1 && j>0 && row[metrics[j-1]]===k) {
        td.classList.add("leader");
        td.setAttribute("aria-label",w.win+" · "+td.textContent);
      }
      tr.append(td);
    });
    body.append(tr);
  }
  const show=guess!==-1;
  node("feedback").hidden=!show;
  node("feedback").classList.toggle("other",show && sizes[guess]!==row[metrics[selected]]);
  node("answer").textContent=show?(sizes[guess]===row[metrics[selected]]?w.ok:w.no):"";
  node("best").textContent=show?w.win+" · "+result(row,w):"";
  node("weak").hidden=!show || !warning(row);
  node("help").hidden=!show;
  node("download").hidden=!show;
  node("use").hidden=!show;
}
function nameList() {
  const now=names.value || "ES";
  const places=Array.from(new Set(data.map(r=>r.geo)));
  const sort=new Intl.Collator(lang.value);
  names.replaceChildren(...places.sort((a,b)=>sort.compare(place(a),place(b))).map(code=>new Option(place(code),code)));
  names.value=now;
}
function clear() { guess=-1;render(); }
for (let i=0;i<3;i++) {
  node("metric"+i).onclick=()=>{selected=i;clear();};
  node("choice"+i).onclick=()=>{guess=i;render();};
}
names.onchange=time.onchange=clear;
lang.onchange=()=>{nameList();render();};
node("download").onclick=()=>{
  if (guess<0) return;
  const url=URL.createObjectURL(new Blob([JSON.stringify(makeNote(),null,2)+"\n"],{type:"application/json"}));
  const link=document.createElement("a");
  link.href=url;
  link.download=["Evidence",names.value,time.value,metrics[selected],sizes[guess],lang.value].join("-")+".json";
  document.body.append(link);link.click();link.remove();
  setTimeout(()=>URL.revokeObjectURL(url),30000);
};
nameList();
render();
node("app").hidden=false;
