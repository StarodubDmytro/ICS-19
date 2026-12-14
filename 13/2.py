import film

film1 = film.FILM("Avatar", "James Cameron", "20th Century Studios", 1000, 2009)
film2 = film.FILM("Titanic", "James Cameron", "Paramount Pictures", 2000, 1997)
film3 = film.FILM("Inception", "Christopher Nolan", "Warner Bros", 800, 2010)

film1.AddMoney(500)
film2.AddMoney(300)
film3.AddMoney(700)

film1.Show()
film2.Show()
film3.Show()
