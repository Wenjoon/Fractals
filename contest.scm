;;; Scheme Recursive Art Contest Entry
;;;
;;; Please do not include your name or personal info in this file.
;;;
;;; Title: <Your title here>
;;;
;;; Description:
;;;   <It's your masterpiece.
;;;    Use these three lines to describe
;;;    its inner meaning.>

(define res 50)
(define counter 8)
(define (for i f)
    (if (> i 0)
        (begin 
            (f)
            (for (- i 1) f)
        )
    )
)

(define (complexsquare c)
    (define a (car c))
    (define b (car (cdr c)))
    (list (- (* a a) (* b b)) (* 2 a b))
)

(define (complexabs c)
    (define a (car c))
    (define b (car (cdr c)))
    (sqrt (+ (* a a) (* b b)))
)

(define (mandelbrot_check c z count)
    (define z2 (list (+ (car (complexsquare z)) (car c)) (+ (car (cdr (complexsquare z))) (car (cdr c)))))
    (cond 
        ((> (complexabs z) 2) count)
        ((> count 0) (mandelbrot_check c z2 (- count 1)))
        (else counter)
    )
)

(define (zoom x y w c)
    (define x2 (+ (/ (* x w) res) (car c)))
    (define y2 (+ (/ (* y w) res) (car (cdr c))))
    (list x2 y2)
)

(define (draw)
    (penup)
    (speed 1000)
    (define position (list (- 0 res) (/ res 2)))
        (for res
            (lambda ()
                (for (* 2 res)
                    (lambda ()
                        (goto (car position) (car (cdr position)))
                        (define color (mandelbrot_check (zoom (car position) (car (cdr position)) 2 (list -1 0)) (list 0 0) 8))
                                (pixel (car position) (car (cdr position)) (rgb (- 1 (/ color counter)) 0 (- 1 (/ color counter))))
                        (set! position (list (+ (car position) 1) (car (cdr position))))
                    )
                )
                (set! position (list (- 0 res) (- (car (cdr position)) 1)))
            )
        )
    (exitonclick)
)
; Please leave this last line alone. You may add additional procedures above
; this line.
(draw)