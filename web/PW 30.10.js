var listaInvertida = [];
var i;
for (i = listaA.length - 1; i >= 0; i--) {
    listaInvertida.push(listaA[i]);
}

var listaPares = [];
for (i = 0; i < listaA.length; i++) {
    if (listaA[i] % 2 === 0) {
        listaPares.push(listaA[i]);
    }
}