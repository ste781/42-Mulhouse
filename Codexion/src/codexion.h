/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   codexion.h                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: snannett <snannett@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/31 19:17:47 by snannett          #+#    #+#             */
/*   Updated: 2026/11/01 17:49:12 by snannett         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef CODEXION_Hz
# define CODEXION_H
# include <pthread.h>
# include <time.h>
# include <sys/time.h>
# include <stdlib.h>
# include <string.h>
# include <stdio.h>
# include <unistd.h>

typedef struct s_parser
{
	int		total_coder;
	size_t	time_to_burnout;
	size_t	time_to_compile;
	size_t	time_to_debug;
	size_t	time_to_refactor;
	int		number_of_compile_required;
	size_t	dongle_cooldowm;
	char	*scheduler;
}	t_parser;

typedef struct s_coder	t_coder;

typedef struct s_dongle
{
	pthread_mutex_t	mutex;
	size_t			is_available;
	int				is_taken;
	t_coder			*neighbor[2];
	int				number;
	pthread_cond_t	trigger;
}	t_dongle;

typedef struct s_simulation
{
	int				burnout;
	t_parser		*parser;
	pthread_t		monitor_thread;
	pthread_t		*list_coder;
	t_dongle		*list_dongle;
	t_coder			*coders;
	int				finisher_coders;
	size_t			start_time;
	int				count;
	int				compile_required;
	pthread_mutex_t	write_block;
}	t_simulation;

typedef struct s_coder
{
	int				id;
	int				first;
	int				second;
	int				count;
	t_simulation	*sim;
	size_t			last_compile;
}	t_coder;

int		init_coder_dongle(t_simulation *coder, t_parser *data, int count);
int		end(t_simulation *sim, t_parser *data);
size_t	time_ms(void);
void	liberation(
			t_simulation *sim, int choice, t_coder *coder, int dongle_id);
void	*simulation(void *arg);
void	smart_sleep(t_coder *coder, size_t sleep, size_t start);
void	wait_and_take_dongle(
			t_coder *coder, t_simulation *sim, int dongle_id, size_t now);
void	print_action(
			t_coder *coder, char *action, unsigned int sleep, char color);
int		is_burnout(t_simulation *sim, int lock);
#endif