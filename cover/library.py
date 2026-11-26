# the nine cell libraray specifying the (name, area, delay, pattern)

# a pattern is basically a tree written as nested tuples: 
# example: 
# ("INV",x)  describes an INV gate with input x
#  ( "AND", y, x) an AND2 gate with y, x as the inputs


# and " a, b, c," in a patterna are placeholders(inputs), They mark the points where the cell takes its inputs
# they dont stand for something specifc, untill mapped
# for example: NAND2 can be represented like
#              ( "INV", ("AND2", "a", "b"))

# INV whose child is AND2, and AND2 has 2 inputs a and b, as to what a and b it could be another cell or one of the inputs





LIBRARY = [
    # INV
    ("INV",   2, 1, ("INV", "a")),

    # AND2 is made up of inputs a and b 
    ("AND2",  4, 2, ("AND2", "a", "b")),

    # NAND2, which is INV with input AND2 with inputs a, b 
    ("NAND2", 3, 1, ("INV", ("AND2", "a", "b"))),


    ("NOR2",  3, 2, ("AND2", ("INV", "a"), ("INV", "b"))),

    ("NAND3", 4, 2, ("INV", ("AND2", ("AND2", "a", "b"), "c"))),

    ("AOI21", 4, 2, ("AND2", ("INV", "a"), ("INV", ("AND2", "b", "c")))),

    ("OAI21", 4, 2, ("INV", ("AND2", ("INV", ("AND2", ("INV", "a"), ("INV", "b"))), "c"))),

    ("XNOR2", 8, 3, ("AND2", ("INV", ("AND2", "a", ("INV", "b"))),
                     
                             ("INV", ("AND2", ("INV", "a"), "b")))),

    ("XOR2",  8, 3, ("INV", ("AND2", ("INV", ("AND2", "a", ("INV", "b"))),
                             
                                    ("INV", ("AND2", ("INV", "a"), "b"))))),
]