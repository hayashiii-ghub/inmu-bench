// 完成品（runs/<回>/app/）のコードを、読み込むときに直す。元のファイルは書き換えない

/** 完成品の曲のコードを、4つの部品（太鼓・低音・伴奏・歌）を別々に返す形に直す。4つを足すと、元の曲と同じ音になる */
export const split = (source: string): string => {
  const mix = "  drums(); bass(); stabs(); singers();\n";
  const end = /  const out = new AudioBuffer[^]*$/;
  if (!source.includes(mix) || !end.test(source)) throw new Error("曲のコードの作りが違います");
  return source
    .replace("window.makeSound", "window.makeParts")
    .replace(
      mix,
      `  const parts = [drums, bass, stabs, singers].map((play) => { L.fill(0); R.fill(0); play(); return [L.slice(), R.slice()]; });
  L.fill(0); R.fill(0); for (const [l, r] of parts) for (let i = 0; i < N; i++) { L[i] += l[i]; R[i] += r[i]; }\n`,
    )
    .replace(
      end,
      "  return parts.map((part) => part.map((side) => side.map((v, i) => v * gain[i])));\n};\n",
    );
};

/** 髪を生やす計算は数秒かかる。window.plant があれば、毛のない頭だけを先に渡し、毛はあとから植えられる形に直す */
export const shave = (source: string): string => {
  const make = "function makeHair(H, key, U) {\n";
  if (source.split(make).length !== 2) throw new Error("髪のコードの作りが違います");
  return source.replace(
    make,
    `${make}  if (window.plant) return window.plant(new THREE.Mesh(new THREE.BufferGeometry(), HAIRMAT(H, key, U)));\n`,
  );
};
