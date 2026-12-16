# Visualizador de mídia

Use para consultar imagem e reproduzir vídeo ou áudio na superfície designada pelo projeto. O componente apresenta a fonte autorizada e devolve as intenções de navegação. O consumidor decide autorização, obtenção de prévias, entrega do original e contexto de retorno à [galeria](media-gallery.md) ou à tela anterior.

## Apresentação e controles

- Receba identidade, título, tipo de mídia, descrição acessível, fonte autorizada com tipo MIME e capacidades de navegação e download. Mantenha título e comandos legíveis dentro da área disponível. Preserve a proporção da imagem. Use controles nativos especializados para áudio e vídeo e inicie reprodução após ação da pessoa.
- Distinga ausência de item, carregamento, pronto, indisponível, formato incompatível e falha de leitura ou decodificação. Apresente a causa aplicável em mensagem localizada, preserve a identidade do item e ofereça acesso ao original quando autorizado. Use um comando com nome acessível contextual por ação. Voltar, Anterior, Próximo e Baixar devolvem intenções à tela.
- Reporte espera e retomada com base nos eventos nativos da mídia ativa. Preserve a distinção entre espera de reprodução, carregamento da prévia e processamento no servidor. Uma prévia substituta autorizada pode recuperar uma falha anterior para o mesmo item.
- Ao trocar de item, sair do estado de reprodução, voltar ou desmontar, pause e desvincule a fonte para interromper a mídia anterior. Descarte eventos atrasados da sessão encerrada. O consumidor conserva responsabilidade pela validade e liberação das fontes que fornece.

## Verificação

- Verifique imagem, vídeo e áudio reais nos formatos declarados, controles nativos, foco, leitor de tela, toque e espaço útil. Exercite ausência de fonte, formato incompatível, erro de leitura ou decodificação e apresentação de alternativa apenas onde houver autorização.
- Alterne itens e estados durante reprodução e espera, volte à superfície anterior e confirme encerramento da reprodução, descarte de eventos atrasados e recuperação ao carregar uma fonte nova.
- No Rinos One, o Manual `/dev` demonstra imagem, vídeo e áudio sintéticos locais. Registre essa evidência separadamente da homologação dos formatos e codecs suportados, da acessibilidade e da responsividade, que permanece pendente no item 4.3.4 daquele projeto.
