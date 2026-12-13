<?php
$servidor = "localhost";
$usuario = "aluno";
$senha = "SUA_SENHA";
$banco = "teste";

// Criar a minha conexão
$conexao = mysqli_connect($servidor, $usuario, $senha, $banco);

if ($conexao == false) {
  die("Conexão falhou: " . mysqli_connect_error());
}


$sql = "SELECT * FROM cursos";

$retorno = mysqli_query($conexao, $sql);


if (mysqli_num_rows($retorno) > 0) {
  
  while($linha = mysqli_fetch_assoc($retorno)) {
    echo "Codigo: " . $linha["cod"]. " - Curso: " . $linha["curso"]. " Vagas " . $linha["vagas"]. " Periodo " . $linha["periodo"] . "<br>";
  }

} else {
  echo "Nenhum resultado encontrado!";
}

mysqli_close($conexao);

?>