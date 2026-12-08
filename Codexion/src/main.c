/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   main.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: snannett <snannett@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/31 18:50:07 by snannett          #+#    #+#             */
/*   Updated: 2026/11/01 17:49:01 by snannett         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "codexion.h"

int	parser(char **element, t_parser *data, int i, int j)
{
	while (++i <= 7)
	{
		if (element[i][0] == '\0')
			return (1);
		j = -1;
		while (element[i][++j] != '\0')
			if (!(element[i][j] >= '0' && element[i][j] <= '9'))
				return (1);
	}
	data->total_coder = atoi(element[1]);
	data->time_to_burnout = atoi(element[2]);
	data->time_to_compile = atoi(element[3]);
	data->time_to_debug = atoi(element[4]);
	data->time_to_refactor = atoi(element[5]);
	data->number_of_compile_required = atoi(element[6]);
	data->dongle_cooldowm = atoi(element[7]);
	if (strcmp(element[8], "fifo") != 0 && strcmp(element[8], "edf") != 0)
		return (1);
	data->scheduler = element[8];
	if (data->total_coder <= 0 || data->time_to_burnout == 0
		|| data->time_to_compile == 0 || data->time_to_debug == 0
		|| data->time_to_refactor == 0 || data->number_of_compile_required <= 0)
		return (1);
	return (0);
}

void	*monitor(void *arg)
{
	t_simulation	*sim;
	int				done;

	sim = (t_simulation *)arg;
	while (is_burnout(sim, 0) == 0)
	{
		sim->count = -1;
		done = 0;
		while (++sim->count < sim->parser->total_coder)
		{
			pthread_mutex_lock(&sim->write_block);
			if (sim->coders[sim->count].count >= sim->compile_required)
				done++;
			else if (time_ms() - sim->coders[sim->count].last_compile
				>= sim->parser->time_to_burnout)
				return (pthread_mutex_unlock(&sim->write_block),
					print_action(
						&sim->coders[sim->count], "burned out", 0, '1'), NULL);
			pthread_mutex_unlock(&sim->write_block);
		}
		if (done == sim->parser->total_coder)
			return (NULL);
		usleep(500);
	}
	return (NULL);
}

void	smart_sleep(t_coder *coder, size_t sleep, size_t start)
{
	while (is_burnout(coder->sim, 0) == 0 && (time_ms() - start) < sleep)
		usleep(500);
}

int	end(t_simulation *sim, t_parser *data)
{
	int	count;

	count = 0;
	while (count < data->total_coder)
		pthread_join(sim->list_coder[count++], NULL);
	pthread_join(sim->monitor_thread, NULL);
	count = 0;
	while (count < data->total_coder)
	{
		pthread_cond_destroy(&sim->list_dongle[count].trigger);
		pthread_mutex_destroy(&sim->list_dongle[count++].mutex);
	}
	pthread_mutex_destroy(&sim->write_block);
	return (liberation(sim, 0, NULL, 0), 0);
}

int	main(int argc, char **argv)
{
	t_parser		data;
	t_simulation	sim;

	if (argc == 9)
	{
		if (parser(argv, &data, 0, 0) == 1)
			return (1);
		sim.burnout = 0;
		sim.compile_required = data.number_of_compile_required;
		sim.list_dongle = malloc(data.total_coder * sizeof(t_dongle));
		if (!sim.list_dongle)
			return (1);
		sim.list_coder = malloc(data.total_coder * sizeof(pthread_t));
		if (!sim.list_coder)
			return (free(sim.list_dongle), 1);
		if (init_coder_dongle(&sim, &data, 0) == 1)
			return (1);
		pthread_create(&sim.monitor_thread, NULL, monitor, &sim);
		return (end(&sim, &data), 0);
	}
	else
		return (1);
}
