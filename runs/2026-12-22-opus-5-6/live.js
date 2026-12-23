// お題の動画の time 秒にあたる1コマを、完成品（app/）に描かせる。準備ができるまでは false を返す
export default (app, time) => {
  if (!app.show) return false;
  // show に渡すのは、作った範囲の頭（4.189秒）から数えた拍。曲は毎分133拍
  app.show(((time - 4.189) * 133) / 60);
};
