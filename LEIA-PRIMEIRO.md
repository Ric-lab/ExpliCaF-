# Explicafé · Continuidade entre Codex, Claude Code e Gemini

Os três podem assumir qualquer etapa. Antes de editar, siga o [protocolo](docs/skills/00-sempre.md), confira o [ponto de retomada](docs/HANDOFF.md) e as [tarefas](docs/todo.json). Confira os PRs abertos para evitar trabalho duplicado. A base do piloto é `trabalho/piloto-curto`.

Para continuar EF-008, leia o [guia](docs/skills/piloto-curto.md). Compare os roteiros de Pedro e Noé. Preserve a arte do último piloto de Noé, nunca dê rosto a Deus e faça a pergunta inicial conduzir a uma resposta clara. Mantenha o timbre da referência E, com nuances naturais.

## Produção local

No ambiente autorizado, leia também o LEIA-PRIMEIRO.md da pasta privada acima deste checkout. Ali ficam os comandos de restauração e síntese. Use o pacote privado em diretório separado. Não substitua o checkout atualizado pelo histórico do pacote. Sem acesso local ao material, avance com roteiro e montagem de demonstração e registre o que falta validar.

Sintetize offline. Nunca envie gravações, perfis de voz, vídeos privados, players com áudio embutido ou chaves para este repositório, chats ou APIs. Não publique episódios.

Ao encerrar, atualize HANDOFF e todo.json, registre testes e próximo passo, revise os arquivos preparados e envie a branch para revisão com a autenticação própria do ambiente. Informe o commit e o PR ao próximo parceiro.

## Acervo compartilhado 001

O [acervo criptografado](https://github.com/Ric-lab/ExpliCaF-/tree/acervo-001) inclui voz original, testes, material de produção, players, histórico e scripts de restauração. A autorização cobre a cópia cifrada. Mantenha a chave fora do GitHub. Qualquer um dos três assistentes pode operar a mesma VM autorizada com a chave montada como arquivo privado. Nunca mostre a chave em logs ou conversas.

Se a pasta de produção já existe, use-a diretamente. Para recuperar em outra máquina autorizada, abra um diretório novo fora do checkout com Git, Bash, GnuPG e unzip. Defina EXPLICAFE_KEY como caminho absoluto do arquivo de chave. Execute o seguinte bloco em Bash.

```bash
set -euo pipefail
umask 077
test -r "${EXPLICAFE_KEY:?Informe o caminho da chave}"
git clone --depth 1 --single-branch --branch acervo-001 https://github.com/Ric-lab/ExpliCaF-.git partes
test "$(git -C partes rev-parse HEAD)" = 31d57d786dbb03bc7efc12373cc7462ae4256018
cat partes/acervo.gpg.??? | gpg --batch --pinentry-mode loopback --passphrase-file "$EXPLICAFE_KEY" --output producao.zip --decrypt
echo 'e8fdc27d80e180b379209ade126db2170bbb41afd7eb06623ce71f9523047eac  producao.zip' | sha256sum -c -
mkdir producao
unzip -q producao.zip -d producao
```

Leia o LEIA-PRIMEIRO.md extraído. Os pesos públicos são restaurados à parte. O pacote é uma fotografia anterior ao PR #2. Use a branch de trabalho para o estado editorial atual. Mudanças posteriores no material privado precisam de nova versão cifrada.
