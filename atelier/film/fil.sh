# lance un essai en ne gardant que l'utile
timeout ${T:-560} python3 "$@" 2>&1 | grep -v "404\|KHR\|^Traceback\|^  File\|~~\|\^\^\|^    self\.\|^----\|^Exception occ\|shutil\|fdst\|super()\|method()\|Connection\|copyfile"
