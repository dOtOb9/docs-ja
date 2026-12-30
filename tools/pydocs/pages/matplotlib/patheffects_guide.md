# パスエフェクトガイド

キャンバス上でオブジェクトがたどるパスを定義する方法を説明します。

Matplotlibの[[patheffects]]モジュールは、[[path.Path]]を使って描画できるどのArtistにも、複数の描画の段階を適用する機能を提供します。

パスエフェクトを適用できるArtistには、[[patches.Patch]]、[[lines.Line2D]]、[[collections.Collection]]があり、[[text.Text]]にも適用できます。それぞれのArtistのパスエフェクトは、[[artist.Artist.set_path_effects|Artist.set_path_effects]]メソッドで制御します。このメソッドは、[[~patheffects.AbstractPathEffect]]インスタンスの反復可能オブジェクトを受け取ります。

最も単純なパスエフェクトは[[~patheffects.Normal]]エフェクトで、何の効果も付けずにArtistを描画します。

@@1@@

このプロットは、パスエフェクトを使わない場合に予想されるものと何も変わらないように見えますが、テキストの描画はパスエフェクトのフレームワークを使うように変わっています。これで、もっと面白い例への可能性が開けます。

## 影を付ける {#adding-a-shadow}

[[~patheffects.Normal]]よりもずっと面白いパスエフェクトは、ドロップシャドウです。これは、パスに基づくどのArtistにも適用できます。[[~patheffects.SimplePatchShadow]]クラスと[[~patheffects.SimpleLineShadow]]クラスは、元のArtistの下に、塗りつぶしたパッチまたは線のパッチを描いて、これを行います。

@@2@@

この例には、パスエフェクトを設定する方法が2つあることに注目してください。1つ目は、`with*`クラスを使い、目的の機能のあとに「normal」エフェクトを自動的に含めます。それに対して2つ目は、描画する2つのパスエフェクトを明示的に定義しています。

## Artistを目立たせる {#making-an-artist-stand-out}

Artistを見た目で目立たせる良い方法の1つは、実際のArtistの下に、はっきりした色で輪郭を描くことです。[[~patheffects.Stroke]]パスエフェクトを使うと、これを比較的簡単に行えます。

@@3@@

この効果が得られるのは、テキストのパスを2回描いているからだということに注意してください。1回目は太い黒の線で描き、2回目はその上に元のテキストのパスを描いています。

[[~patheffects.Stroke]]、[[~patheffects.SimplePatchShadow]]、[[~patheffects.SimpleLineShadow]]のキーワードが、Artistの通常のキーワード（*facecolor*、*edgecolor*など）ではないことに気づいたかもしれません。これは、これらのパスエフェクトが、Matplotlibの低いレベルで動作しているためです。実際に受け取るキーワードは、[[matplotlib.backend_bases.GraphicsContextBase]]インスタンスのものです。これらは、新しいバックエンドを簡単に作れるように設計されたもので、利用者向けのインターフェイスとして設計されたものではありません。

## パスエフェクトのArtistをさらに細かく制御する {#greater-control-of-the-path-effect-artist}

すでに述べたように、一部のパスエフェクトは、ほとんどの利用者が慣れているよりも低いレベルで動作します。そのため、*facecolor*や*edgecolor*のようなキーワードを設定すると、AttributeErrorが発生します。幸い、元のパスを使って[[patches.PathPatch]]クラスを作る、汎用の[[~patheffects.PathPatchEffect]]パスエフェクトがあります。このエフェクトのキーワードは、[[patches.PathPatch]]のキーワードと同じです。

@@4@@
