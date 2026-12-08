NAME = codexion
CC = cc
CFLAGS = -Wall -Werror -Wextra -pthread
INCLUDES = -Iincludes

SRCS = src/main.c \
	src/init.c \
	src/simulation.c

OBJS = $(SRCS:.c=.o)

all: $(NAME)

$(NAME): $(OBJS)
	$(CC) $(CFLAGS) $(INCLUDES) $(OBJS) -o $(NAME)

%.o: %.c
	$(CC) $(CFLAGS) $(INCLUDES) -c $< -o $@

clean:
	rm -f $(OBJS)

fclean: clean
	rm -f $(NAME)

re: fclean all

debug: CFLAGS += -g 
debug: fclean all
	@echo "Compiled $(NAME) with debugging symbols"

.PHONY: NAME all clean fclean re
