# Wiki-site

Owner: SIS/HARD, conforme `repositories.md`.

## Estrutura de referência

```text
wiki-site/
├── content/       # textos por página
├── components/    # elementos reutilizáveis
├── layouts/       # estrutura das páginas
├── assets/        # arquivos locais de desenvolvimento
├── styles/        # identidade visual
├── scripts/       # build e validação
└── tests/         # testes
```

A escolha de framework depende do benchmarking e das regras oficiais de 2027. Esta árvore não substitui o repositório oficial.

## Conteúdo

Cada página deve identificar autor, revisor, estado, referências e origem dos dados. Dados brutos ficam no repositório responsável. Resultados consolidados entram na Wiki após revisão.

## Publicação

O GitHub serve ao desenvolvimento interno. A entrega oficial utiliza o GitLab do iGEM. Conferir as regras vigentes antes de definir o pipeline.

## Freeze

Executar build limpo, conferir páginas exigidas, referências, assets e links. Testar a versão publicada, registrar o commit e preservar uma versão recuperável. Não publicar sem autorização.
