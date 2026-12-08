/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   init.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: snannett <snannett@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/31 18:49:52 by snannett          #+#    #+#             */
/*   Updated: 2026/10/31 18:51:01 by snannett         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "codexion.h"

size_t	time_ms(void)
{
	struct timeval	tv;

	gettimeofday(&tv, NULL);
	return (((size_t)tv.tv_sec * 1000) + ((size_t)tv.tv_usec / 1000));
}

void	liberation(t_simulation *sim, int choice, t_coder *coder, int dongle_id)
{
	t_coder	*swap;

	if (choice == 0)
		return (free(sim->list_coder), free(sim->list_dongle),
			free(sim->coders));
	pthread_mutex_lock(&sim->write_block);
	if (choice != 0 && (!sim->list_dongle[dongle_id].neighbor[0]))
		sim->list_dongle[dongle_id].neighbor[0] = coder;
	else if (choice != 0 && (!sim->list_dongle[dongle_id].neighbor[1]))
	{
		if (strcmp(sim->parser->scheduler, "fifo") == 0)
			sim->list_dongle[dongle_id].neighbor[1] = coder;
		if (strcmp(sim->parser->scheduler, "edf") == 0)
		{
			if (sim->list_dongle[dongle_id].neighbor[0]->last_compile > coder
				->last_compile)
			{
				swap = sim->list_dongle[dongle_id].neighbor[0];
				sim->list_dongle[dongle_id].neighbor[0] = coder;
				sim->list_dongle[dongle_id].neighbor[1] = swap;
			}
			else
				sim->list_dongle[dongle_id].neighbor[1] = coder;
		}
	}
}

void	wait_and_take_dongle(t_coder *coder,
	t_simulation *sim, int dongle_id, size_t now)
{
	pthread_mutex_unlock(&sim->list_dongle[dongle_id].mutex);
	while (is_burnout(sim, 0) == 0)
	{
		now = time_ms();
		pthread_mutex_lock(&sim->list_dongle[dongle_id].mutex);
		if (now >= sim->list_dongle[dongle_id].is_available
			&& sim->list_dongle[dongle_id].is_taken == 0
			&& sim->list_dongle[dongle_id].neighbor[0] == coder)
		{
			sim->list_dongle[dongle_id].is_taken = 1;
			sim->list_dongle[dongle_id].neighbor[0] = sim
				->list_dongle[dongle_id].neighbor[1];
			sim->list_dongle[dongle_id].neighbor[1] = NULL;
			return (pthread_mutex_unlock(&sim->list_dongle[dongle_id].mutex),
				print_action(coder, "has taken a dongle", 0, '3'));
		}
		else if ((sim->list_dongle[dongle_id].is_taken == 1
				|| sim->list_dongle[dongle_id].neighbor[0] != coder)
			&& is_burnout(sim, 0) == 0)
			pthread_cond_wait(&sim->list_dongle[dongle_id].trigger,
				&sim->list_dongle[dongle_id].mutex);
		pthread_mutex_unlock(&sim->list_dongle[dongle_id].mutex);
		usleep(200);
	}
}

int	create_coder(t_simulation *sim, int id, int count)
{
	sim->coders[id].id = id + 1;
	sim->coders[id].sim = sim;
	sim->coders[id].count = 0;
	sim->coders[id].last_compile = sim->start_time;
	if (pthread_create(&sim->list_coder[id], NULL,
			simulation, &sim->coders[id]) != 0)
	{
		pthread_mutex_lock(&sim->write_block);
		sim->burnout = 1;
		pthread_mutex_unlock(&sim->write_block);
		while (count < id)
			pthread_join(sim->list_coder[count++], NULL);
		return (0);
	}
	return (1);
}

int	init_coder_dongle(t_simulation *sim, t_parser *data, int count)
{
	sim->parser = data;
	sim->coders = malloc(data->total_coder * sizeof(t_coder));
	if (!sim->coders)
		return (free(sim->list_coder), free(sim->list_dongle), 1);
	count = 0;
	pthread_mutex_init(&sim->write_block, NULL);
	while (count < data->total_coder)
	{
		sim->list_dongle[count].is_available = 0;
		sim->list_dongle[count].is_taken = 0;
		sim->list_dongle[count].neighbor[0] = NULL;
		sim->list_dongle[count].neighbor[1] = NULL;
		pthread_cond_init(&sim->list_dongle[count].trigger, NULL);
		pthread_mutex_init(&sim->list_dongle[count++].mutex, NULL);
	}
	count = 0;
	sim->start_time = time_ms();
	while (count < data->total_coder)
		if (create_coder(sim, count++, 0) == 0)
			return (liberation(sim, 0, NULL, 0), 1);
	return (0);
}
