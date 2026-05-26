# language: pt
Funcionalidade: Compra com sucesso
  Cenario: Cliente compra um teclado com cupom valido
    Dado que existe o produto "teclado" com estoque
    Quando o cliente compra "teclado" usando o cupom "GEEK20"
    Entao a compra deve ser aprovada com valor 160.0
