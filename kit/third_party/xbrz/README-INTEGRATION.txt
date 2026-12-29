xBRZ real - credito e licenciamento

Autor do algoritmo original: Zenju.
Fonte C++ utilizada: https://github.com/atheros/xbrzscale/tree/master/xbrz
Arquivos integrados: xbrz.cpp, xbrz.h, xbrz_config.h, xbrz_tools.h.
Licenca do xBRZ: GNU GPL version 3 (ver LICENSE-xBRZ-GPLv3.txt).
A excecao especial de linking listada no codigo original nao inclui este port.
Por isso, a distribuicao de binarios que incorporem xBRZ pode implicar obrigacoes
de licenciamento GPLv3 para a obra combinada, inclusive disponibilizar o codigo
fonte correspondente em termos compativeis. Para uso pessoal local, os arquivos
permanecem no projeto e o JAR original nunca e modificado.

Integracao v0.28:
- Opcoes > Display > FILTRO GRAFICO: ORIGINAL, BILINEAR, CRT, XBRZ 2X, XBRZ 3X, XBRZ 4X.
- xBRZ roda no CPU na imagem final do jogo; texture resultante exibida no Direct3D 11
  (e via StretchDIBits caso Direct3D esteja indisponivel).
- Cache reutiliza a ampliacao quando o frame fonte nao mudou, evitando recalculos
  e uploads GPU a cada refresh de 120/240 FPS. Reprocessamento no maximo ~30 vezes/s.
- Taxa de apresentacao e distinta da velocidade de simulacao do jogo J2ME.
- O processamento xBRZ nao altera o JAR, sprites originais nem arquivo de save.
