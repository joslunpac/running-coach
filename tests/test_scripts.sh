#!/usr/bin/env bash
# Pruebas de los scripts del plugin. Uso: tests/test_scripts.sh (desde cualquier sitio)
set -u
cd "$(dirname "$0")"
R=../scripts/rc.py; DB=../scripts/dashboard.py; F=fixtures; T=$(mktemp -d); fallos=0
ok() { if cmp -s "$1" "$2"; then echo "ok   $3"; else echo "FALLO $3"; diff "$1" "$2" | head -5; fallos=$((fallos+1)); fi; }
python3 $R cuadre $F/eventos.json --desde 2027-01-04 --hasta 2027-01-10 --objetivo 30 > $T/cuadre.json;            ok esperado/cuadre.json $T/cuadre.json "rc cuadre"
python3 $R cruce $F/eventos.json $F/actividades.json --desde 2027-01-04 --hasta 2027-01-10 --hoy 2027-01-11 > $T/c.json; ok esperado/cruce.json $T/c.json "rc cruce"
python3 $R cruce $F/eventos.json $F/actividades_alt.json --desde 2027-01-04 --hasta 2027-01-10 --hoy 2027-01-11 > $T/c2.json; ok esperado/cruce.json $T/c2.json "adaptador: cruce con otro formato de MCP"
python3 $R zapatillas $F/actividades.json --desde 2027-01-04 --hasta 2027-01-10 > $T/z.json;                          ok esperado/zapatillas.json $T/z.json "rc zapatillas"
python3 $R zapatillas $F/actividades_alt.json --desde 2027-01-04 --hasta 2027-01-10 > $T/z2.json;                     ok esperado/zapatillas.json $T/z2.json "adaptador: zapatillas con otro formato"
python3 $R nota $F/eventos.json --seccion "Marcas personales" > $T/p.txt;                                             ok esperado/nota.txt $T/p.txt "rc nota (sección en la nota Atleta)"
python3 $R nota $F/eventos.json --seccion Objetivo --fecha 2026-12-01 > $T/p2.txt;                                    ok esperado/nota_fecha.txt $T/p2.txt "rc nota (Perfil del plan de una fecha)"
python3 $R marcas $F/detalles.json --tabla $F/tabla.json > $T/m.json;                                                 ok esperado/marcas.json $T/m.json "rc marcas"
python3 $R marcas $F/detalles.json --tabla $F/tabla.json --carreras $F/carreras.json --afinadas $F/afinadas.json > $T/ma.json; ok esperado/marcas_afinadas.json $T/ma.json "rc marcas (carreras y afinadas)"
python3 $R tablero $F/marcas_atleta.txt --titulo "Mejores marcas de prueba" > $T/tb.json;                                ok esperado/tablero.json $T/tb.json "rc tablero"
python3 $R tramo $F/tramo.json --distancia 5K > $T/tr.json;                                                          ok esperado/tramo.json $T/tr.json "rc tramo"
python3 $R riegel --ref 10=40:34 --ref 21.0975=1:36:00 --objetivo 42.195 > $T/r.json;                                 ok esperado/riegel.json $T/r.json "rc riegel"
python3 $R pauta --gph 45 --producto "Gel A=25" --distancia 21.0975 --ritmo 4:29 --primera 35 --puestos 5,10,15,20 > $T/pa.json; ok esperado/pauta.json $T/pa.json "rc pauta"
python3 $R validar sesion $F/texto_ok.txt --titulo "Rodaje fácil" > $T/v1.json;                                       ok esperado/validar_ok.json $T/v1.json "rc validar (correcto)"
if python3 $R validar sesion $F/texto_mal.txt --titulo "Rodaje fácil" > $T/v2.json; then echo "FALLO validar no detecta el error"; fallos=$((fallos+1)); fi
ok esperado/validar_mal.json $T/v2.json "rc validar (con errores)"
for r in 01 02 03 04 05 06; do python3 $R ref $r > /dev/null || { echo "FALLO ref $r"; fallos=$((fallos+1)); }; done; echo "ok   rc ref (6 referencias)"
mkdir -p $T/db && cp -r $F/in $T/db/ && python3 run_dashboard.py $DB $F/data.json $T/db/in $T/db.json; ok esperado/dashboard_build.json $T/db.json "dashboard build"
rm -f $T/db/in/carrera_*.txt
( cd $T/db && cp "$OLDPWD/$F/data.json" . && python3 "$OLDPWD/$DB" build data.json in patch.json > /dev/null && python3 "$OLDPWD/$DB" merge data.json patch.json out.json > merge.txt ) && grep -q OK $T/db/merge.txt && echo "ok   dashboard merge y validate" || { echo "FALLO dashboard merge"; cat $T/db/merge.txt; fallos=$((fallos+1)); }
python3 sin_datos_personales.py .. || fallos=$((fallos+1))
rm -rf $T
[ $fallos -eq 0 ] && echo "Todas las pruebas superadas" || { echo "$fallos pruebas fallidas"; exit 1; }
